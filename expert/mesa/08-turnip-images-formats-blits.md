# Turnip's images, formats, clears and blits

> **Project:** Mesa · **Pin:** `d6cc2dc2e495` (3 Dec 2026) · **AI rules:** [short form](../00-ai-rules.md#mesa)
> **Read this when:** a texture, render target or copy is wrong only on Turnip; a game is slower than expected and you suspect UBWC is off; a format is missing from `vkGetPhysicalDeviceFormatProperties2`; a border colour, a resolve or a clear is wrong; you are changing `tu_image.cc`, `tu_formats.cc`, `tu_clear_blit.cc`, `tu_sampler.cc` or `src/freedreno/fdl/`.
> **Read first:** [05](05-turnip-architecture.md) (the driver's layout) and [07](07-turnip-tiled-rendering.md) (GMEM, sysmem and the tile loads and stores that reuse the blit code); for the Windows path on the phone, [the stack file](../01-stack-on-the-fold7.md).
> **Covers:** `src/freedreno/vulkan/` (`tu_image.cc`, `tu_formats.cc`, `tu_clear_blit.cc`, `tu_buffer.cc`, `tu_buffer_view.cc`, `tu_sampler.cc`, the border-colour and limit parts of `tu_device.cc`, `tu_pipeline.cc` for sample locations), `src/freedreno/fdl/` (`fd6_layout.c`, `fd6_view.cc`, `fd6_format_table.c`, `freedreno_layout.h`), `src/freedreno/common/` (`freedreno_ubwc.h`, `freedreno_devices.py`), and DXVK's `dxvk_image.cpp` at `736e80bedeb4` for the format lists it passes.

## 1. The model in one screen

An image is one `struct tu_image` holding up to three `struct fdl_layout`, one per plane (D32S8 is two planes, NV12 two, three-plane YUV three). The layout library `fdl` decides every byte of placement; Turnip decides only the inputs.

```text
vkCreateImage           tu_image_init(): tile mode, UBWC yes/no, is_mutable, per-plane fdl6_layout_image()
                        + LRZ buffer appended (depth, no external plane layouts)
vkCreateImageView       tu_image_view_init() -> fdl6_view_init(): descriptor, storage descriptor,
                        RB_MRT_BUF_INFO, 2D-engine source/dest words, resolve and LRZ words
copies, blits, clears   tu_clear_blit.cc: r2d_ops (the 2D engine, "A2D") or r3d_ops (a draw with
                        internal shaders), or on A750 and A8XX the generic clear (a blit event)
```

- **UBWC** (bandwidth compression with a separate flag buffer) is on unless a rule turns it off: `ubwc_possible()` (format, usage, samples, mips, quirks), the mutable-format rules in `tu_image_init()`, `VK_IMAGE_COMPRESSION_DISABLED_EXT`, `TU_DEBUG=noubwc`, or a linear tile mode. On A830, which has `ubwc_all_formats_compatible`, a mutable image keeps UBWC whenever every format in its list could have UBWC on its own.
- **Tiling** is `TILE6_3` unless the image is forced linear. Small mips of a tiled image fall back to linear by themselves (the "linear fallback"), except for depth/stencil ("Linear D/S is not supported by HW", says `fd6_layout.c`).
- **Formats** come from one table, `formats[]` in `fd6_format_table.c`: each pipe format has a vertex, a texture and a render-target hardware format and a swap. `tu_physical_device_get_format_properties()` turns "which of the three exist" into Vulkan feature bits, then removes features by rule.
- **The 2D engine is the default** for copies, blits, resolves and image clears. The 3D path is used when the 2D engine cannot do it: a multisampled destination, a Y plane of NV12, BC1 RGB, a cubic filter, scaling in Z, some rotations, and A702's wide-format resolves.

## 2. Map

| File | What lives there | Start reading at |
|---|---|---|
| `src/freedreno/vulkan/tu_image.cc` | Image creation, UBWC and tiling decisions, image views, subresource layout, sparse image binds, Android deferred images | `tu_image_init()`, `ubwc_possible()`, `tu_image_view_init()`, `tu_bind_sparse_image()` |
| `src/freedreno/vulkan/tu_formats.cc` | Format features, image format properties, external memory properties | `tu_physical_device_get_format_properties()`, `tu_get_image_format_properties()` |
| `src/freedreno/fdl/fd6_format_table.c` | The format table, swaps, per-generation format removals | `fd6_texture_format()`, `fd6_texture_format_supported()`, `fd6_color_format_supported()` |
| `src/freedreno/fdl/fd6_layout.c` | Pitch, alignment, mip and layer placement, UBWC metadata placement, sparse mip tail | `fdl6_layout_image()`, `fdl6_get_ubwc_blockwidth()` |
| `src/freedreno/fdl/fd6_view.cc` | Texture and storage descriptors, swizzles, the per-view register words; buffer descriptors | `fdl6_view_init()`, `fdl6_format_swiz()`, `fdl6_buffer_view_init()` |
| `src/freedreno/common/freedreno_ubwc.h` | Which formats share a UBWC encoding | `fd6_ubwc_compat_mode()` |
| `src/freedreno/vulkan/tu_clear_blit.cc` | Every copy, blit, resolve and clear, inside and outside render passes | `struct blit_ops`, `tu6_blit_image()`, `tu_copy_image_to_image()`, `clear_image()`, `tu_CmdClearAttachments()` |
| `src/freedreno/vulkan/tu_sampler.cc`, `tu_device.cc` | Sampler descriptors; the border-colour table in the global buffer; limits | `tu_CreateSampler()`, `struct tu6_global` |
| `src/freedreno/vulkan/tu_buffer.cc`, `tu_buffer_view.cc` | Buffers (sparse, capture/replay), texel-buffer descriptors | `tu_CreateBuffer()`, `tu_CreateBufferView()` |
| `src/freedreno/common/freedreno_devices.py` | The per-generation properties every rule below tests | `a7xx_gen3`, `a8xx_base` |

## 3. Tile modes and the layout

`fdl6_layout_image()` gets `struct fdl_image_params` (format, samples, size, mips, layers, `is_3d`, `ubwc`, `tile_mode`, `is_mutable`, `sparse`, `force_ubwc`, `force_disable_linear_fallback`) and fills `struct fdl_layout` [src].

- **Two tile modes in practice.** Images are `TILE6_3` or `TILE6_LINEAR`; `TILE6_2` appears only in descriptors and blits that address GMEM, in `tu_clear_blit.cc` and `tu_cmd_buffer.cc` [src].
- **`cpp` includes the samples.** `layout->cpp` is block size × samples, so a 4× MSAA RGBA8 image is laid out as 16-byte texels [src].
- **Linear fallback for small mips.** `FDL_LINEAR_FALLBACK_THRESHOLD` is 16. With `supports_linear_mipmap_threshold_in_blocks` (set in `a7xx_base`, so every A7XX and A8XX) the threshold is 16 *blocks*, so 64 texels for a 4×4 compressed format; on A6XX it is 16 texels [src]. A level narrower than the threshold is linear (`fdl_level_linear()`), unless `tile_all` is set. `tile_all` is set for depth/stencil ("Linear D/S is not supported by HW"), for UBWC images on parts without `has_ubwc_linear_mipmap_fallback` (A6XX before `a6xx_gen4`), and when `force_disable_linear_fallback` is passed [src]. An image whose level 0 is already below the threshold loses UBWC, and colour images become wholly linear [src].
- **Alignment.** Tiled: base 4096 bytes; height aligned to 16 rows, or 32 for 1-byte texels and the R8G8 layout [src]. Linear: base 64 bytes; the pitch rounds up to 64 bytes or more (`fdl_set_pitchalign(layout, layout->pitchalign + 6)`), and three-component formats take the pitch alignment of their four-component twin [src]. The last level's height rounds up to 4 rows because the GMEM blits work in 16×4 blocks and may over-fetch [src].
- **Arrays against 3D.** 1D and 2D arrays are "layer first": every level of a layer, then the next layer, with `layer_size` aligned to 4096 [src]. 3D images keep slices per level; the slice size halves per level until the pitch stops halving or alignment would break, then stays at `min_3d_layer_size`, which the descriptor carries as the minimum layer size [src].
- **R8G8 has its own tiling.** `fdl6_is_r8g8_layout()`: a two-component 2-byte format that is not mutable gets the 1-byte alignment and a 16×8 UBWC block, so R8G8 images and other 2-byte images cannot be reinterpreted as each other [src]. The copy code mirrors this with `image_is_r8g8()`, which does not test `is_mutable` [src]; a mutable R8G8 image on A830 is laid out like any 2-byte image but copied as R8G8, which costs a staging copy and is not wrong [inferred].
- **Planes and explicit layouts.** Planes after the first start at a 4096-aligned offset; explicit plane layouts (DRM modifiers, Android buffers) reject mips and 3D, and a pitch that breaks the required alignment fails the creation [src].
- **Sparse.** `params->sparse` records `mip_tail_first_lod`, the first level smaller than a 64 KiB sparse block, and asserts that the mip tail starts page-aligned [src]. Section 9 has the rest.

`TU_DEBUG=layout` prints each layout at creation (`fdl_dump_layout()`); it is one of the flags that can be toggled at run time through `TU_DEBUG_FILE` [src].

## 4. UBWC: when it is on and what turns it off

UBWC needs the tiled mode and a power-of-two `cpp`; `fdl6_layout_image()` drops it for 3-component formats, for `cpp` above 32 bytes (the block-size table ends there) and for 3D images with mips [src]. Before that, `ubwc_possible()` in `tu_image.cc` refuses it for [src]:

| Rule | Why (from the source comment or commit) | A830 |
|---|---|---|
| `is_a702` | No UBWC on A702 | n/a |
| `VK_IMAGE_CREATE_SPARSE_RESIDENCY_BIT` | Unbound blocks would keep stale fast-clear data | off |
| Compressed formats, E5B9G9R9, S8_UINT | Separate stencil has no UBWC enable bit | off |
| SNORM without `ubwc_unorm_snorm_int_compatible` | Copies treat SNORM as UNORM, which used to be incompatible | allowed (`a7xx_gen2` and later) |
| 8-bit single-plane without `has_8bpp_ubwc` | Set in `a6xx_base`, cleared by `a6xx_gen2`, `a6xx_gen3` and `a6xx_gen4`; A7XX and A8XX leave it unset, so false | off |
| 3D with mips | perf_debug "Disabling UBWC for %s 3D image with mipmaps" | off |
| Storage usage without `supports_uav_ubwc` | `a7xx_gen1` and later have it | allowed |
| Depth/stencil with `broken_ds_ubwc_quirk` | Set only for the A690 | n/a |
| `VK_IMAGE_USAGE_HOST_TRANSFER_BIT_EXT` | "We don't support compressing or decompressing on the CPU" | off |
| D24S8, stencil sampled or an input attachment, without `use_z24uint_s8uint` | The A630 has no `FMT6_Z24_UINT_S8_UINT`; border colours | allowed (see below) |
| D24S8 or X8D24 multisampled, without `has_z24uint_s8uint` or with `broken_msaa_z24s8_ubwc_quirk` | The A640 alias format is broken under MSAA (`34d4699a5cd`) | allowed |
| R64_UINT, R64_SINT | No reason given in the source | off |

`device->use_z24uint_s8uint` is `has_z24uint_s8uint` unless the application enabled `customBorderColorWithoutFormat` **and** drirc sets `tu_enable_d24s8_border_color_workaround` (default false) [src]. Since `9a247643ebd` (landed 13 May 2026) enabling the feature alone no longer costs D24S8 its UBWC; the driver instead reports `depthStencilSwizzleOneSupport` false unless that drirc option is set [log].

**Mutable formats** (`VK_IMAGE_CREATE_MUTABLE_FORMAT_BIT`, colour only). `tu6_mutable_format_list_ubwc_compatible()` passes when the format list has one entry, or when every entry has the same `fd6_ubwc_compat_mode()` class (for example R8G8B8A8 UNORM and SRGB, or UINT and SINT; from `a7xx_gen2` on, `ubwc_unorm_snorm_int_compatible` puts UNORM, SRGB, SNORM, UINT and SINT in one class) [src]. A missing or empty list fails. When the check fails [src]:

- NV12 (`VK_FORMAT_G8_B8R8_2PLANE_420_UNORM`) becomes linear without UBWC on every part, because its Y plane has its own compression.
- Without `ubwc_all_formats_compatible` (everything before A750), UBWC goes off, and the image becomes linear as well if the list reinterprets R8G8 as R16 or contains a format with a swap; no list at all counts as both.
- With it (`a7xx_gen3`, and so A830), the image stays tiled, `is_mutable` is set, and UBWC stays on if every listed format passes `ubwc_possible()`. No list means no UBWC.

```cpp src=src/freedreno/vulkan/tu_image.cc
static bool
format_list_ubwc_possible(struct tu_device *dev,
                          const VkImageFormatListCreateInfo *fmt_list,
                          const VkImageCreateInfo *create_info)
{
   /* If there is no format list, we may have to assume that a
    * UBWC-incompatible format may be used.
    * TODO: limit based on compatiblity class
    */
   if (!fmt_list || !fmt_list->viewFormatCount)
      return false;
```

`is_mutable` changes the hardware format and swap: `fd6_pipe2swap()` returns WZYX for a tiled non-mutable image ("CCU ignores swap and always uses WZYX when tiled"), and the real swap when the image is mutable, with `MUTABLEEN` set in the descriptor [src]. DXVK passes a format list whenever it sets the mutable flag and has view formats (`dxvk_image.cpp`, "so that drivers can better enable compression") [src], so on A830 most typeless D3D11 textures keep UBWC [inferred]; 8-bit and block-compressed formats have no UBWC on A830 in any case (the `ubwc_possible()` table above).

**Compressed images viewed as uncompressed** (`VK_IMAGE_CREATE_BLOCK_TEXEL_VIEW_COMPATIBLE_BIT` with an uncompressed format in the list): on parts without the threshold in blocks, the linear fallback would start at a different level for the two views, so `force_disable_linear_fallback` keeps every level tiled (`580ce1c911c`, fixed by `ddd0c551689` to test the create flag, not a usage flag) [log].

**Other switches** [src]: `VK_IMAGE_COMPRESSION_DISABLED_EXT` turns UBWC off (`86509c1247f`), and `vkGetImageSubresourceLayout2` and the format query report the result (`9d2be1b632f`, `6699db0d174`); `DRM_FORMAT_MOD_QCOM_COMPRESSED` sets `force_ubwc`; `TU_DEBUG=noubwc` turns it off for every image. `noubwc` is read at start-up only: it is not in `tu_runtime_debug_flags` [src].

## 5. Forced linear, and the other per-image decisions

`tu_image_init()` forces `TILE6_LINEAR` (and so no UBWC) for [src]: `VK_IMAGE_TILING_LINEAR`; `DRM_FORMAT_MOD_LINEAR` (and WSI scanout images, which `tu_CreateImage()` gives that modifier); the formats `tiling_possible()` refuses (`VK_FORMAT_G8_B8_R8_3PLANE_420_UNORM`, `VK_FORMAT_G8B8G8R8_422_UNORM`, `VK_FORMAT_B8G8R8G8_422_UNORM`); 1D images; fragment density maps (sampled on the CPU); host-transfer images with a swapped format, and R8G8 host-transfer images; shading-rate attachments narrower than 16; and the mutable cases of section 4. Sparse residency asserts the tiled mode.

Then, per plane: the D32S8 stencil plane gets no UBWC; subsampled images with FDM offsets get extra width and height; `fdl6_layout_image()` runs. After the planes, depth images get the LRZ buffer appended unless the image has external plane layouts (`50623f710a3`, landed 17 Nov 2026: "the external allocator doesn't reserve space for LRZ") [log], and subsampled images get their metadata [src].

## 6. Image views and the per-view state

`tu_image_view_init()` picks the plane format, composes swizzles and calls `fdl6_view_init()` [src]:

- **Format by aspect** (`tu_format_for_aspect()`): D24S8 is `PIPE_FORMAT_Z24X8_UNORM` for depth, `PIPE_FORMAT_X24S8_UINT` for stencil, and `PIPE_FORMAT_Z24_UNORM_S8_UINT_AS_R8G8B8A8` for the colour aspect the blit code uses internally [src]. Stencil of D24S8 is sampled as `FMT6_Z24_UINT_S8_UINT` when the device's `use_z24uint_s8uint` is set, otherwise as `FMT6_8_8_8_8_UINT` with the XYZW swap so stencil lands in X (the comment says the old swizzle approach broke custom border colours) [src].
- **D32S8** is two images: `view_ds_other_aspect` holds the second plane, and `tu_image_view_fdl_view()` returns the depth or stencil view [src].
- **NV12 plane 0** viewed as R8_UNORM uses `PIPE_FORMAT_Y8_UNORM`, because the Y plane's UBWC differs; a UBWC 2-plane YUV view uses `FMT6_R8_G8B8_2PLANE_420_UNORM` (`cbdef9823c8`, landed 1 Sep 2026) [src].
- **Swizzles**: `fdl6_format_swiz()` adds the hidden swizzle of the format (BC1 RGB alpha to 1, depth and stencil replication), then the view's and the YCbCr conversion's are composed [src]. The descriptor word that holds them moved: `A6XX_TEX_MEMOBJ_0_SWIZ_X` and its neighbours on A6XX and A7XX, `A8XX_TEX_MEMOBJ_3_SWIZ_X` on A8XX (`fdl6_texswiz()`) [src].
- **What one view carries** (`struct fdl6_view`): the sampled `descriptor` and a separate `storage_descriptor` (D24S8 storage uses the `AS_R8G8B8A8` alias with UBWC, R64 uses `FMT6_32_32_UINT`), `RB_MRT_BUF_INFO` and `SP_PS_MRT_REG` for rendering, `TPL1_A2D_SRC_TEXTURE_INFO` and `RB_A2D_DEST_BUFFER_INFO` for the 2D engine, `RB_RESOLVE_SYSTEM_BUFFER_INFO` for blit events, `GRAS_LRZ_VIEW_INFO`, and the UBWC flag address and pitch [src]. Every copy builds temporary views with `tu_image_view_copy()` or `tu_image_view_blit()`, so a fix to view state reaches copies too [src].

## 7. Formats and their feature bits

`tu_physical_device_get_format_properties()` starts from three questions on the table: is there a vertex format, a texture format (at linear tiling), a render-target format [src]. Then:

- **Buffer features**: vertex buffer if a vertex format exists; uniform texel buffer if a texture format exists; storage texel buffer if a colour format exists [src]. All buffer features are removed for YCbCr, depth/stencil and compressed formats (compressed since `42d6332b720`, 3 Sep 2026), and `1f8011224d4` dropped the transfer bits from buffer features of every format [log].
- **Non-power-of-two formats** (RGB8, RGB16, RGB32): texel buffers only; no sampling, transfer or rendering, because "they're not renderable" and copies would need workarounds [src]. The layout code learned them in `67a980ee95f` (landed 8 Jul 2025) [log].
- **Sampling and transfer**: power-of-two texture formats get transfer, sampled and min/max filtering; non-YCbCr ones also get `BLIT_SRC`; linear filtering unless the format is integer, or one of A702's unfilterable list [src].
- **Rendering**: a colour format adds colour attachment, `VK_FORMAT_FEATURE_2_BLIT_DST_BIT`, storage image (not for depth/stencil, `1538621f465`), blend unless integer; atomics only for R32_UINT, R32_SINT, R32_SFLOAT (and the R64 formats below) [src]. Packed 16-bit formats with three or more channels lose storage [src].
- **Depth/stencil**: `DEPTH_STENCIL_ATTACHMENT` is optimal-only, because linear depth cannot be rendered in sysmem mode ("the blob also disables linear depth rendering") [src]. D32S8 has no linear features at all [src]. Depth and stencil images must be 2D [src]. Host image copy is not offered for depth formats or non-power-of-two formats (`ae3d900e37b`, landed 23 Jan 2026: HIC would need LRZ status per slice on A8XX) [log].
- **R64_UINT/R64_SINT** with `has_64b_image_atomics` (`a7xx_gen2` and later): storage, atomics and transfer only; they are stored and copied as R32G32_UINT [src].
- **Removed per generation** [src]: ASTC HDR without `has_astc_hdr` (the A6XX low tier); BPTC on A702 (BC as a whole is off there, `textureCompressionBC`); E5B9G9R9 as a render target before A7XX (`fd6_color_format_supported()`, since `9dc3410512d`).
- **Compressed formats** are native: ETC2, EAC, ASTC LDR and HDR, BC1–BC7 are table entries, and no emulation path exists in `tu_formats.cc` [src]. The RGTC formats map to the `_FAST` hardware variants [src].
- **YUV**: NV12 two-plane and three-plane 420, the 422 interleaved formats; `FMT6_NV12_4R` for Gallium's renderable NV12 (`286fa7dc869`), YUYV (`302b944b41d`), P010 texture-only and linear-only (`ccb3d1b3eab`, landed 1 Dec 2026) [log]. Three-plane 420 cannot be tiled, but its optimal features are kept because YCbCr conversion requires them [src]. YCbCr formats get midpoint chroma; multi-planar ones also cosited chroma and linear chroma filtering, and a separate reconstruction filter with `has_separate_chroma_filter` [src].
- **Sample counts** (`tu_get_image_format_properties()`): 2× and 4× for optimal 2D colour or depth attachments without storage, FDM or shading-rate usage; 8× on A7XX and later for formats of 64 bits or less; cube-compatible images only with the MSRTSS flag (`b1b55a6481c`, landed 30 Nov 2026) [src]. The device limits (`framebufferColorSampleCounts` and the sampled-image counts) list 1, 2 and 4 only [src], so an application that sizes MSAA from the limits does not use 8× [inferred].
- **Limits**: 1D and 2D 16384 wide, 3D 2048 cubed; 15 mips for 2D, 12 for 3D; 2048 layers (`maxImageArrayLayers` is 256 on A702) [src].

`tu_GetPhysicalDeviceImageFormatProperties2()` also answers DRM modifiers: only `DRM_FORMAT_MOD_LINEAR` and `DRM_FORMAT_MOD_QCOM_COMPRESSED`, never with subsampled or sparse images, and the compressed modifier only when `ubwc_possible()` and the format list allow it and compression is not disabled [src].

## 8. Copies, blits, resolves and clears

`struct blit_ops` has two implementations: `r2d_ops` (the 2D engine: source and destination registers, `CP_BLIT`) and `r3d_ops` (a draw with internal shaders from `tu_init_clear_blit_shaders()`; it leaves its own pipeline state bound, so `vkCmdResolveImage2` and the sysmem resolve call `tu_disable_draw_states()` after it) [src]. The 2D engine's internal type comes from the size of the red channel (`format_to_ifmt()`) and cannot multisample a destination ("A2D does not support unresolve") [src].

| Operation | Default | Goes to the 3D path when [src] |
|---|---|---|
| `vkCmdBlitImage2` | r2d with the mirror as a rotation | the destination is multisampled; the source is BC1 RGB (its alpha needs a swizzle); the filter is cubic; Z is scaled; a rotated blit that the 2D engine cannot express |
| `vkCmdCopyImage2` | r2d | the destination is multisampled; either side is the NV12 Y plane; MSAA with a 16-bit float format |
| `vkCmdCopyBufferToImage2` | r2d | the destination is the NV12 Y plane (unless rotated) |
| `vkCmdCopyImageToBuffer2` | r2d | the source is the NV12 Y plane (unless rotated) |
| `vkCmdResolveImage2` | r2d, averaging in the engine | A702 and a format it cannot filter linearly (`5106d00dd3d`) |
| Sysmem end-of-pass resolve | r2d | the destination is multisampled, or the A702 case |
| `vkCmdClearColorImage`, `vkCmdClearDepthStencilImage` | the generic clear on parts with `has_generic_clear` (`a7xx_gen3`: A750 and A8XX); r2d elsewhere | multisampled images without the generic clear |

```cpp src=src/freedreno/vulkan/tu_clear_blit.cc
   unsigned blit_param = rotate[mirror_y][mirror_x];
   if (dst_image->layout[0].nr_samples > 1 ||
       src_image->vk.format == VK_FORMAT_BC1_RGB_UNORM_BLOCK ||
       src_image->vk.format == VK_FORMAT_BC1_RGB_SRGB_BLOCK ||
       filter == VK_FILTER_CUBIC_EXT ||
       z_scale) {
      ops = &r3d_ops<CHIP>;
      blit_param = z_scale ? R3D_Z_SCALE : 0;
   }
```

**Copy formats.** `copy_format()` copies bits, not values: a compressed format becomes the unsigned format of its block size (8 bytes: R32G32_UINT; 16: R32G32B32A32_UINT), SNORM becomes UNORM (SNORM would clamp 0x80 to 0x81), E5B9G9R9 becomes R32_UINT, R64 becomes R32G32_UINT, D32S8 and YCbCr go per plane [src]. Offsets and extents of compressed images are divided by the block size (`copy_compressed()`) [src].

**Copies between images of different formats** (`tu_copy_image_to_image()`), in order [src]:

1. Same copy format: direct.
2. D24S8 to or from an 8-bit format: the 8-bit side is treated as S8, and S8 against D24S8 is reinterpreted as A8_UNORM by `fixup_src_format()` and `fixup_dst_format()` to avoid a swap that "seems to sometimes not work".
3. One side linear: reinterpret it with the other side's format.
4. R8G8 layout against any other 2-byte layout, or either format with a non-identity swap: **staging copy**.
5. One side without UBWC, or a mutable source: reinterpret that side.
6. Both UBWC and not mutable: staging copy, with perf_debug "TODO: Do in-place UBWC decompression for UBWC->UBWC blits".

The staging copy lays out a linear image in the device scratch buffer, copies into it, cleans and invalidates the colour CCU and the cache, waits for idle, then copies out (`ee10938beed`: the CCU relies on `cpp` staying the same) [log]. The code tests `src_image->layout[0].is_mutable` in the destination's swap check (step 4) and in the destination branch of step 5 [src]; whether the destination's own flag was meant is a question for the code's owners [inferred].

**Buffer copies and alignment.** The 2D engine wants 64-byte aligned addresses and pitches. On A7XX and later, `r2d_src_buffer_unaligned()` reads an unaligned source: A7XX rounds the address down to 64 bytes and passes the remainder as `start_offset_texels`, A8XX takes the address as it is [src]. Writing to an unaligned buffer, and reading one on A6XX, still goes row by row, and a row that crosses `MAX_VIEWPORT_SIZE` (16384) after alignment is split in two (`8faf76a7546`, `a288b774034`, landed 26 Aug 2025) [log]. Unaligned buffer writes go through the colour CCU as incoherent writes, so `handle_buffer_unaligned_store()` flushes first [src]. `TU_DEBUG=unaligned_store` exists as a run-time flag [src].

**Image clears.** `clear_image()` uses the generic clear (`clear_image_event_blit()`, a `BLIT_EVENT_CLEAR` in sysmem clear mode) where `use_generic_clear_for_image_clear()` allows it. That excludes R8G8 images on parts with the quirk `QCTDD12766770_r8g8_fc_alignment` (set in `a7xx_gen3`, so A750 and A830): a fast-clear value at some sizes (the comment gives 960×540) followed by a GMEM pass can fault the GPU [src]. The generic clear bypasses the CCU, so the command invalidates the colour CCU before and cleans the blit cache after [src]. The 2D clear packs E5B9G9R9 into R32_UINT itself; since `cf2c11b5eea` only when the 2D path is used, not for multisampled images, which go through the 3D path [log]. Clear values are packed in software to match each hardware path (`38a10950e39`, `6a7d3020a78`, landed 11 Jun 2026), and D16 clear values are quantised first because the engines round differently (`7f6cd7f9aab`) [log].

**Clears inside a pass** (`tu_CmdClearAttachments()`): depth clears disable LRZ for the pass; parts with `has_generic_clear` use `tu_clear_attachments_generic()` unless predication is on or the GMEM layout is unknown (a secondary command buffer). Otherwise `tu_clear_attachments()` draws (sysmem, predicated, secondaries, custom resolve, or an attachment with conditional loads or stores) or emits GMEM blits under a render-mode condition [src]. [07](07-turnip-tiled-rendering.md) section 8 has the tile side.

**D24S8 in GMEM on A7XX and later** must be treated as `FMT6_Z24_UNORM_S8_UINT_AS_R8G8B8A8` even without UBWC (`blit_base_format()`; "misrendering around the edges" otherwise), and the 3D load path overrides the prebaked `RB_MRT_BUF_INFO` for it (`9417ce287c2`) [src][log].

**A8XX differences in this file** [src]: GMEM addresses are plain offsets with `TILE6_2` (no `gmem_base` added); unaligned buffer sources need no 64-byte rounding; sampler and texture descriptor words are laid out differently (for example `A8XX_TEX_MEMOBJ_4_SRGB` against `A6XX_TEX_MEMOBJ_0_SRGB`).

## 9. Buffers, buffer views, sparse and external memory

- **Buffers** align to 64 bytes, or to the OS page size when sparse (`tu_GetDeviceBufferMemoryRequirements()`) [src]. Sparse buffers reserve a VMA at creation (`tu_sparse_vma_init()`); residency buffers map unbound pages to zero; capture/replay addresses come from `VkBufferOpaqueCaptureAddressCreateInfo` or the descriptor capture data [src].
- **Texel buffers** (`fdl6_buffer_view_init()`): on A6XX and A7XX the descriptor holds a 64-byte aligned base and a texel offset, and non-power-of-two texels may step the base back by 64 bytes up to twice to make the offset exact (`153345a840c`) [src][log]; `minTexelBufferOffsetAlignment` is 64 with single-texel alignment [src]. A8XX stores the full address and an element count [src]. `max_texel_buffer_range_elements` is `1 << 27` before A8XX and `(1 << 29) - 1` on A8XX, the D3D12 value, so the drirc-controlled texel-buffer and SSBO range emulation for vkd3d-proton (`enable_texel_buffer_emulation`, `enable_ssbo_emulation`) exists only for generation 7 and earlier [src].
- **Sparse images**: `sparseBinding` needs `has_sparse`; residency needs `has_sparse_prr`, and 2D image residency also `ubwc_all_formats_compatible` [src]. On KGSL both come from probing virtual BOs (`kgsl_is_virtual_bo_supported()`); on msm, from VM_BIND and `MSM_PARAM_HAS_PRR` [src]. Residency images must be 2D, optimal, single-plane, without host transfer or FDM usage, and get no UBWC [src]. The native macrotile is 4 KiB, so `tu_bind_sparse_image()` emulates the 64 KiB tiles D3D needs and has to follow the bank swizzle so aliasing works (`73cd30791b1` fixed its column merging) [src][log]. Whether the phone's kernel passes the KGSL probe is a [lead]: the project's DirectX 12 probe ([result](../../kit/wine/results/2026-12-02-d3d12-probe-1.txt)) reports tiled resources working through a driver stack configured by WRAPPER variables and does not name Turnip.
- **External memory**: opaque FD and DMA-BUF for 2D images only, dedicated-only; host allocations importable [src]. Android hardware buffers and native-buffer aliases are created deferred (`c22e4022a86`, landed 23 Apr 2026): `tu_CreateImage()` stores the create info, and `tu_android_get_wsi_memory()` runs `tu_image_init()` at bind with the modifier and plane layouts of the buffer [src][log]. Whether a format such as S8_UINT can be imported is left to gralloc (`6d453f2636f` reverted `d2e2681ef6c`, landed 17 Nov 2026) [log].

## 10. Samplers and border colours

`tu_CreateSampler()` writes four descriptor words; A8XX moves fields between them (for example `A8XX_TEX_SAMP_1_REDUCTION_MODE` against `A6XX_TEX_SAMP_2_REDUCTION_MODE`) [src].

- **Fixed border colours**: when the sampler's format is known, or drirc sets `tu_enable_fast_border_color_for_undefined_formats`, the hardware constants are used (`A6XX_BORDER_COLOR_0_0_0_0`, `A6XX_BORDER_COLOR_0_0_0_1`, `A6XX_BORDER_COLOR_1_1_1_1`) [src]. The default configuration turns the option on for DXVK and vkd3d-proton, which "never sample [D24S8] with border color" [src]. Otherwise the `BCOLOR` index is the `VkBorderColor` value into a six-entry built-in table.
- **The table**: `struct tu6_global` holds `bcolor_builtin[TU_BORDER_COLOR_BUILTIN]` (6) followed by `bcolor[]`; the custom part has `TU_BORDER_COLOR_COUNT` (4096) slots and exists only when `customBorderColors` is enabled. Both `TPL1_GFX_BORDER_COLOR_BASE` and `TPL1_CS_BORDER_COLOR_BASE` point at `bcolor_builtin`, so a custom colour's index is its slot plus 6 [src]. Slots come from a bitset under the device mutex, and capture/replay reuses the recorded slot (`2451cb698ea`) [src][log]. `tu6_pack_border_color()` stores each colour in several encodings (fp32, then 16-bit for integers, or the unorm, snorm, float16, packed, 8-bit, 10-bit, Z24 and sRGB fields) [src]. For integer D24S8 colours with `use_z24uint_s8uint`, the stencil value is copied to the second component, where `FMT6_Z24_UINT_S8_UINT` reads it [src]. A8XX's fetch of the border colour from sampler memory was fixed in `ea8de0742bc` [log].
- **Anisotropy**: `util_last_bit(MIN2(maxAnisotropy >> 1, 8))`, so 16 gives `A6XX_TEX_ANISO_16`, other values round down to a power of two, and values below 2 turn it off; `maxSamplerAnisotropy` is 16 [src].
- **LOD**: min and max LOD are clamped to [0, 4095/256]; `maxSamplerLodBias` is 4095/256 [src].
- **YCbCr**: the conversion's chroma filter sets `CHROMA_LINEAR`; its swizzle and chroma offsets go into the image view (section 6) [src].
- **Coordinates**: drirc's `tu_use_tex_coord_round_nearest_even_mode` (on for DXVK and vkd3d-proton) gives D3D's rounding instead of Vulkan's truncation [src].

## 11. Sample locations and MSAA outside the tiles

- `VK_EXT_sample_locations` needs `has_sample_locations` (`a6xx_gen3` and later, all A7XX and A8XX); counts 2× and 4× only, a 1×1 grid, coordinates [0, 0.9375] with 4 sub-pixel bits [src]. `tu6_emit_sample_locations()` writes the GRAS and RB copies, and the TPL1 copy only up to A7XX [src].
- In sysmem mode an MSAA attachment is rendered in memory and resolved by `resolve_sysmem()` (2D engine, or 3D as in section 8); copies between multisampled images use the 3D path, and so do clears of them where the generic clear is not available [src]. MSRTSS never needs to spill to memory, so its query reports optimal for every supported format [src].

## Invariants

- **I1. One layout decides every address.** Descriptors, the 2D engine, GMEM stores and the CPU copy code all read `struct fdl_layout`; never compute an offset outside `fdl`.
- **I2. Depth and stencil levels are not mixed.** A tiled depth image is tiled at every level (`tile_all`), and a linear depth image cannot be an attachment, because linear depth cannot be rendered in sysmem mode.
- **I3. UBWC is decided at creation.** Every rule in `ubwc_possible()` must hold for every view format the image may get, which is why a missing format list costs UBWC.
- **I4. Tiled non-mutable images use the WZYX swap.** The CCU ignores the swap when tiled, so swapped formats need `is_mutable` or linear tiling to be reinterpreted.
- **I5. Copies move bits.** `copy_format()` must map each format to one with the same bits and no conversion (SNORM as UNORM, compressed as UINT).
- **I6. R8G8 is its own layout family.** Keep `fdl6_is_r8g8_layout()`, `image_is_r8g8()` and the mutable rules consistent.
- **I7. Custom border colour slot plus 6.** The built-in and custom entries share one base register.

## Pitfalls

- **P1. A feature request that cost UBWC** [log] `9a247643ebd`: enabling every advertised feature turned on `customBorderColorWithoutFormat`, which turned UBWC off for sampled D24S8 and broke D24S8 sharing between devices. The fix moved the restriction to `depthStencilSwizzleOneSupport`.
- **P2. MSAA D24S8 through the colour alias** [log] `34d4699a5cd` (landed 30 Nov 2026): broken on the A640 with UBWC; a new property, `broken_msaa_z24s8_ubwc_quirk`, turns UBWC off there.
- **P3. Mip levels that tile differently in two views** [log] `580ce1c911c`, `ddd0c551689`: a compressed image and its uncompressed views reached the linear threshold at different levels.
- **P4. Depth written as colour while blit events run** [log] `656ca73b946` (A7XX): the 3D load path corrupted depth/stencil until it waited for pending `CP_EVENT_WRITE::BLIT` work; `TU_DEBUG=noconcurrentresolves` hid it.
- **P5. The D24S8 GMEM format** [log] `9417ce287c2`: the 3D load path used the non-alias format without UBWC on A7XX.
- **P6. Stale CCU lines across staging copies** [log] `ee10938beed`.
- **P7. Rows that cross 16384 after alignment** [log] `8faf76a7546`, `a288b774034`.
- **P8. One clear value, three roundings** [log] `7f6cd7f9aab`, `38a10950e39`: the 2D engine, the 3D path and the blit event converted floats differently, so cleared depth failed later tests.
- **P9. A format substitution on the wrong path** [log] `cf2c11b5eea`: MSAA E5B9G9R9 clears were packed for the 2D path while drawn with the 3D path.
- **P10. LRZ written past an imported allocation** [log] `50623f710a3`.
- **P11. Out-of-bounds plane reads for two-plane YUV** [log] `cbdef9823c8`: the view code read three plane layouts for NV12.
- **P12. Modifier fix-ups on ordinary images** [log] `41448bad245`: compression control made `vkGetImageSubresourceLayout2` reach code written for DRM-modifier images only.

## How to change it

- **Enabling a format** (`9dc3410512d`, E5B9G9R9 render targets on A7XX): a table entry or a per-generation rule in `fd6_format_table.c`, the feature bits in `tu_formats.cc`, then every path in `tu_clear_blit.cc` that packs or substitutes formats (clears, `copy_format()`, `format_to_ifmt()`). A texture-only entry can be one line (`ccb3d1b3eab`). Run the format and copy groups of the CTS for the format.
- **Fixing a UBWC rule** (`34d4699a5cd`): add a property in `freedreno_dev_info.h` and set it in `freedreno_devices.py`, then test it in `ubwc_possible()`. `ubwc_possible()` also answers the DRM-modifier query with a null device, so a rule must not need `device`.
- **Adding a blit path** (`5106d00dd3d`, a shader resolve on A702; `5d9cde042b0`, rotated copies): choose `r2d_ops` or `r3d_ops` at the top of the operation; a new shader goes into `tu_init_clear_blit_shaders()`; disable draw states after the 3D path outside a pass.
- Keep `tu_image_init()`'s rules and `tu_get_image_format_properties()`'s answers in step: the query must refuse what creation would turn linear for sparse and modifiers.

## How to check

- `TU_DEBUG=perf` prints why UBWC or tiling was dropped ("Disabling UBWC on %dx%d %s resource due to mutable formats") and when a copy between two UBWC images takes the staging route; the R8G8 and swap staging copies print nothing.
- `TU_DEBUG=layout` dumps every layout; `TU_DEBUG=noubwc` (start-up only) tells a UBWC bug from others.
- `FD_DEV_FEATURES=name=value:...` overrides device properties, for example `ubwc_all_formats_compatible=0`, to reproduce another generation's rules (`freedreno_dev_info.py`).
- CTS groups named in the fix commits: `dEQP-VK.pipeline.*.multisample.*` (`34d4699a5cd`), `dEQP-VK.image.store.*` (`1538621f465`), `dEQP-VK.api.image_compression_control.*` (`d2e2681ef6c`), `dEQP-VK.api.external.memory.android_hardware_buffer.*` (`6d453f2636f`). [11](11-debugging-and-testing.md) covers running them.

## In flux at the pin

Dates are when each commit landed.

- `ccb3d1b3eab` (1 Dec 2026): P010 sampling, linear and texture-only for now.
- `9268904f031` (2 Dec): buffer alignment now uses common helper fields.
- `b1b55a6481c` and `34d4699a5cd` (30 Nov): MSAA for cube-compatible images with MSRTSS; the A640 D24S8 MSAA rule.
- `6d453f2636f` and `50623f710a3` (17 Nov): Android import rules.
- `5c5c6eeca9b` (12 Nov): named descriptor words for the texel-buffer and SSBO emulation.
- `51b547df505` (3 Dec): blit-event resolve exclusions, described in [07](07-turnip-tiled-rendering.md).

## Terms

- **UBWC**: universal bandwidth compression, a per-image flag buffer next to the pixels.
- **Tile mode**: `TILE6_LINEAR`, `TILE6_2` (GMEM) or `TILE6_3` (the tiled memory layout).
- **Linear fallback**: small mips of a tiled image stored linear.
- **Swap**: the component order the hardware applies (WZYX is identity).
- **Mutable**: an image created to be viewed with other formats; `is_mutable` in the layout.
- **r2d, r3d**: the 2D-engine path and the draw path of `tu_clear_blit.cc`.
- **Generic clear**: the blit-event clear of A750 and A8XX.
- **Staging copy**: a copy through a linear scratch image.
- **HIC**: host image copy, `VK_EXT_host_image_copy`.
- **MSRTSS**: `VK_EXT_multisampled_render_to_single_sampled`.

## Not covered

- The CPU tiling code (`fd6_tiled_memcpy.cc`) behind host image copy, and `tu_CopyMemoryToImageEXT()` beyond its UBWC rule.
- Descriptor sets and how image and buffer descriptors are written into them: a separate file.
- LRZ layout and fast clear (`fdl6_lrz_layout_init()`): see [07](07-turnip-tiled-rendering.md).
- Subsampled images and FDM offsets beyond the extra size they add.
- The Android build and gralloc side of AHB import.
- Nothing here was measured on the phone; the A830 column is read from the device table.

<!-- anchors-ignore: 736e80bedeb4 dxvk_image.cpp | DXVK names and the DXVK pin, checked against the DXVK tree -->
