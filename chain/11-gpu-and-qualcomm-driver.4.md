# Link 11, page 4: The GPU and Qualcomm's own driver, continued

Page 4 of [link 11](11-gpu-and-qualcomm-driver.md), whose first page holds the question, what the link rests on and the earlier lines. Lines here continue link 11's numbering (`python3 kit/f7.py chain next 11` gives the next free IDs) and are never moved to another page.

## Data

| ID | Fact | Label | Source |
|---|---|---|---|
| D11.179 | The sentence "Certain optional features available subject to Carrier and OEM selection for an additional fee." is in Qualcomm's older Snapdragon 8 Elite product brief, 87-83196-1 Rev A (Qualcomm's own PDF copy, ©2024, SM8750-AB, 4.32 GHz), and names no feature; Rev D (docs.qualcomm.com; SM8750-AB and -AC, up to 4.47 GHz), which lists the same game features, does not have it. Refines S11.3: the fee sentence is only in the older Rev A brief and names no feature. | [vendor] | [adreno-830/notes/platform-vendor-features](../research/adreno-830/notes/platform-vendor-features.md), "Q2. AFME on the 8 Elite: version, who can turn it on, does Samsung use it", under Takeaway; [platform-vendor-features.verify](../research/adreno-830/notes/verification/platform-vendor-features.verify.md), row pv-54 and "Corrected statements for the final report" |
| D11.180 | Qualcomm's Snapdragon 8 Elite product page (a Markdown copy generated 20 Nov 2026, read 3 Dec 2026) says "Adreno Frame Motion Engine 2.0 doubles the frame rate of games, with little impact to power" and "Snapdragon Game Super Resolution 2.0 provides higher quality and lower latency (1 m/s) upscaling", while both product briefs (Rev A and Rev D) say Adreno Frame Motion Engine 2.1. Refines D11.44: Qualcomm's product page says AFME 2.0 against the briefs' 2.1. | [vendor] | [adreno-830/notes/platform-vendor-features](../research/adreno-830/notes/platform-vendor-features.md), "Q2. AFME on the 8 Elite: version, who can turn it on, does Samsung use it", under Cited Findings; [platform-vendor-features.verify](../research/adreno-830/notes/verification/platform-vendor-features.verify.md), rows pv-54 and pv-55, and "Further findings the researcher missed", 6 |
| D11.181 | Android Authority (18 Nov 2024, read as an archive copy), on Samsung's own Frame Booster on recent phones: "anecdotal evidence suggests that Samsung's solution only offers a modest improvement"; it names no device and gives no figure. Refines D10.168: a news site calls the frame booster's gain modest. | [report] | [adreno-830/notes/platform-vendor-features](../research/adreno-830/notes/platform-vendor-features.md), "Q2. AFME on the 8 Elite: version, who can turn it on, does Samsung use it", under Cited Findings |
| D11.182 | Qualcomm's Snapdragon 8 Elite product brief (Rev D) gives its API support as "OpenGL ES 3.2, OpenCL 3.0 FP, Vulkan 1.3", as the platform note quotes it; the note's check quotes only "Vulkan® 1.3" from that brief. | [vendor] | [adreno-830/notes/platform-vendor-features](../research/adreno-830/notes/platform-vendor-features.md), "Q3. Other Snapdragon Elite Gaming features: real APIs against OEM-only", under Cited Findings |

## Logic

| ID | From | Therefore |
|---|---|---|
| L11.53 | D11.126, D11.127, D11.129, D11.12, D10.57, D11.107, D10.30 | Qualcomm's reference SELinux policy for the SM8750 would refuse a targetSdk-35 app both `gpuclk` and `max_gpuclk`, and the adb shell every kgsl file but `gpu_model` and `gpubusy`; on the owner's phone Banana Native F7 (targetSdk 35) read both (D11.12), and the shell read `thermal_pwrlevel` and `max_pwrlevel` (D10.57), then `max_gpuclk`, `clock_mhz` and `gpu_busy_percentage` (D11.107). So Samsung's policy is wider than the reference for apps and the shell, and no "expected refused" drawn from the reference holds for this phone until it is read there [inferred] |
| L11.54 | D11.148, D11.149, D11.150, D11.92 | In Notebookcheck's one lab its Fold 7 review unit's short runs sit at a standard 8 Elite's level, not at the Galaxy S25 Ultra's: Wild Life Extreme 6,126 is 5.6 % above the Honor Magic7 Pro's 5,800 and 10.5 % below the S25 Ultra's 6,845; Steel Nomad Light 2,255 is 0.7 % below the Magic7 Pro's 2,272 and 14.9 % below the S25 Ultra's 2,651. One run each, on different dates [inferred] |
| L11.55 | D11.175, D11.176, D11.4, S11.4, D10.24, D18.26 | Scaled from Qualcomm's 8 Gen 2 timing (0.2952 ms for 2,400 × 1,600), SGSR 1 at the inner screen's 2,184 × 1,968 (4.30 megapixels, 1.12 times as many) costs about 0.33 ms at top clock and at the cover's 2,520 × 1,080 (2.72 megapixels) about 0.21 ms, about 1 % of a 33.3 ms frame, if the Adreno 830 at 1,200 MHz is no slower than the 8 Gen 2's GPU; at a hot session's 160 MHz, if the cost scales with clock (7.5 times), about 2.5 ms. A 16:9 picture letterboxed on the inner screen (D18.26) covers less, so these are upper bounds if SGSR writes at screen size. Either way it is not where Ocarina's time goes [inferred] |
| L11.56 | D11.165, D11.6, D11.3 | At the same 967 MHz step, the standard Snapdragon 8 Elite's bin in Samsung's tree (bin 3, `FC_AA` and `FC_AB`, top 1,100 MHz) votes the top DDR level, fixed, while the Fold 7's 1,200 MHz bin asks 4,224 MHz (up to 4,761): so a clock-for-clock comparison with a standard 8 Elite device (an AYN Odin 3, a OnePlus 13) also compares memory votes, if their kernels use the same table, which was not read [inferred] |

## Conclusions

| ID | From | Conclusion | Status |
|---|---|---|---|

## Settings: what can be changed without building anything

| ID | Setting | Where | Effect | State | From |
|---|---|---|---|---|---|

## Builds: what could be made, and what would prove it

| ID | Build | Rests on | Proof | Status |
|---|---|---|---|---|

## Open items: the data still missing

| ID | The missing data | How to get it | Needs | We expect | It decides |
|---|---|---|---|---|---|

## Where the detail is

| ID | Topic | Read | What is there |
|---|---|---|---|
