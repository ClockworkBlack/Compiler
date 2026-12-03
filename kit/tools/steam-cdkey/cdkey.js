#!/usr/bin/env node
'use strict';

/*
 * Prints the CD key Steam holds for one of your own games: what the desktop client shows under
 * Manage > CD keys. GTA V Legacy (app 271590) uses it as its Rockstar Activation Code.
 *
 *   npm install               once, in this folder
 *   node cdkey.js             GTA V Legacy
 *   node cdkey.js 12345       another app id
 *   node cdkey.js --password  sign in with account name and password instead of a QR code
 *   node cdkey.js --check     no sign-in: checks the libraries and that Steam answers, then stops
 *
 * The sign-in is Steam's own. Either you approve a QR code in the Steam mobile app, or you type
 * your account name and password here and they go to Steam only. Nothing is saved: no token,
 * no key, no file.
 */

const readline = require('readline');
const {Writable} = require('stream');

const DEFAULT_APP = 271590; // Grand Theft Auto V Legacy
const ROCKSTAR_LAUNCHER_URL = 'https://socialclub.rockstargames.com/rockstar-games-launcher';

function fail(message, code) {
	console.error('\n' + message);
	process.exit(code || 1);
}

if (Number(process.versions.node.split('.')[0]) < 14) {
	fail(`Node.js 14 or newer is needed; this is ${process.version}.`, 2);
}

let SteamUser, SteamSession, qrcode = null;
try {
	SteamUser = require('steam-user');
	SteamSession = require('steam-session');
} catch (ex) {
	if (ex.code == 'MODULE_NOT_FOUND') {
		fail('The Steam libraries are not installed yet. Run "npm install" in this folder, then try again.', 2);
	}
	throw ex;
}
try {
	qrcode = require('qrcode-terminal');
} catch (ex) {
	// Optional: without it the link is printed and can be opened on the phone.
}

const {LoginSession, EAuthTokenPlatformType, EAuthSessionGuardType, EResult} = SteamSession;

function parseArgs(argv) {
	let options = {appid: DEFAULT_APP, password: false, check: false};
	for (let arg of argv) {
		if (arg == '--password') {
			options.password = true;
		} else if (arg == '--check') {
			options.check = true;
		} else if (/^\d{1,10}$/.test(arg)) {
			options.appid = Number(arg);
		} else {
			fail('Usage: node cdkey.js [app id] [--password | --check]', 2);
		}
	}
	return options;
}

let terminal = null;
let muted = false;
let pendingLines = [];
let waiting = [];
let inputEnded = false;

/** Asks one question on the terminal. With hidden, what is typed is not shown. */
function ask(question, hidden) {
	if (!terminal) {
		let output = new Writable({
			write(chunk, encoding, callback) {
				if (!muted) {
					process.stdout.write(chunk, encoding);
				}
				callback();
			}
		});
		terminal = readline.createInterface({input: process.stdin, output, terminal: process.stdin.isTTY === true});
		terminal.on('line', (line) => {
			let next = waiting.shift();
			next ? next.resolve(line) : pendingLines.push(line);
		});
		terminal.on('close', () => {
			inputEnded = true;
			waiting.splice(0).forEach((next) => next.reject(new Error('The input ended before an answer was given.')));
		});
	}
	return new Promise((resolve, reject) => {
		let answered = (line) => {
			muted = false;
			if (hidden) {
				process.stdout.write('\n');
			}
			resolve(line.trim());
		};
		muted = false;
		terminal.setPrompt(question);
		terminal.prompt();
		muted = !!hidden;
		if (pendingLines.length) {
			answered(pendingLines.shift());
		} else if (inputEnded) {
			muted = false;
			reject(new Error('The input ended before an answer was given.'));
		} else {
			waiting.push({resolve: answered, reject});
		}
	});
}

async function submitGuardCode(session, prompt) {
	for (;;) {
		let code = await ask(prompt);
		if (!code) {
			return; // wait for approval in the app instead
		}
		try {
			await session.submitSteamGuardCode(code);
			return;
		} catch (ex) {
			if (ex.eresult != EResult.TwoFactorCodeMismatch && ex.eresult != EResult.InvalidLoginAuthCode) {
				throw ex;
			}
			console.log('Steam did not accept that code. Try again.');
		}
	}
}

/** Signs in through Steam's own flow and resolves with a token for one logon. */
async function signIn(usePassword) {
	let session = new LoginSession(EAuthTokenPlatformType.SteamClient, {machineFriendlyName: 'F7 kit (CD key)'});
	session.loginTimeout = 180000;

	let finished = new Promise((resolve, reject) => {
		session.on('authenticated', () => resolve(session.refreshToken));
		session.on('timeout', () => reject(new Error('The sign-in was not approved within 3 minutes. Run the command again.')));
		session.on('error', reject);
	});
	finished.catch(() => {}); // reported by the caller

	if (!usePassword) {
		let start = await session.startWithQR();
		console.log('In the Steam app on your phone: tap the shield (Steam Guard), then "Scan a QR Code", and scan this.\n');
		if (qrcode) {
			qrcode.generate(start.qrChallengeUrl, {small: true});
		}
		console.log('\nIf the code will not scan, open this link on the phone that has the Steam app:\n  ' + start.qrChallengeUrl);
		console.log('\nWaiting for you to approve the sign-in (3 minutes) ...');
		session.on('remoteInteraction', () => console.log('Scanned. Now approve the sign-in in the Steam app.'));
		return finished;
	}

	let accountName = await ask('Steam account name: ');
	let password = await ask('Password (not shown): ', true);
	let start = await session.startWithCredentials({accountName, password});
	password = null;
	if (start.actionRequired) {
		let types = start.validActions.map((action) => action.type);
		if (types.includes(EAuthSessionGuardType.DeviceConfirmation)) {
			console.log('Approve the sign-in in the Steam app on your phone.');
		}
		if (types.includes(EAuthSessionGuardType.EmailConfirmation)) {
			console.log('Steam sent an email to confirm this sign-in.');
		}
		if (types.includes(EAuthSessionGuardType.DeviceCode)) {
			await submitGuardCode(session, 'Steam Guard code from the app (or press Enter after approving in the app): ');
		} else if (types.includes(EAuthSessionGuardType.EmailCode)) {
			await submitGuardCode(session, 'Code from the email Steam just sent: ');
		}
		console.log('Waiting for Steam ...');
	}
	return finished;
}

/** Logs on once, asks for the key, logs off. */
function requestKey(refreshToken, appid) {
	return new Promise((resolve, reject) => {
		let client = new SteamUser({dataDirectory: null, autoRelogin: false});
		let settled = false;
		let finish = (err, key) => {
			if (settled) {
				return;
			}
			settled = true;
			clearTimeout(timer);
			try {
				client.logOff();
			} catch (ex) {
				// not logged on
			}
			err ? reject(err) : resolve(key);
		};
		let timer = setTimeout(() => finish(new Error('Steam did not answer within 60 seconds.')), 60000);

		// steam-user gives Steam 10 seconds per request. A key that Steam has to assign first can
		// take longer, so a request that only ran out of time is sent again.
		let attempt = 0;
		let request = () => {
			attempt++;
			client.getLegacyGameKey(appid).then(({key}) => finish(null, key), (err) => {
				if (!settled && attempt < 4 && isSlowAnswer(err)) {
					console.log('Steam has not answered yet, asking again ...');
					setTimeout(request, 2000);
				} else {
					finish(err);
				}
			});
		};

		client.on('error', (err) => finish(err));
		client.on('loggedOn', request);
		client.logOn({
			refreshToken,
			// A number of our own, so this logon does not replace the one GameNative has open.
			logonID: 1 + Math.floor(Math.random() * 0x7ffffffe),
			machineName: 'F7 kit (CD key)'
		});
	});
}

/** True for an answer that never came or that asks to try again, as opposed to a refusal. */
function isSlowAnswer(err) {
	if (!err) {
		return false;
	}
	if (err.eresult !== undefined) {
		let E = SteamUser.EResult;
		return [E.Busy, E.Timeout, E.Pending, E.ServiceUnavailable, E.TryAnotherCM].includes(err.eresult);
	}
	return /timed? ?out/i.test(err.message || '');
}

/**
 * --check: no sign-in. Confirms the libraries are the ones this script was written against and
 * that Steam answers the first step of the QR sign-in, then cancels that sign-in.
 */
async function selfCheck() {
	let problems = [];
	if (typeof SteamUser.prototype.getLegacyGameKey != 'function') {
		problems.push('steam-user has no getLegacyGameKey');
	}
	if (typeof LoginSession.prototype.startWithQR != 'function' || !EAuthTokenPlatformType || EAuthTokenPlatformType.SteamClient === undefined) {
		problems.push('steam-session has no QR sign-in for the Steam client');
	}
	if (problems.length) {
		fail('check: ' + problems.join('; ') + '. Run "npm install" again in this folder.', 3);
	}
	let session = new LoginSession(EAuthTokenPlatformType.SteamClient, {machineFriendlyName: 'F7 kit (CD key)'});
	session.on('error', () => {});
	let start;
	try {
		start = await session.startWithQR();
	} catch (ex) {
		fail('check: the libraries load, but Steam did not answer the sign-in request: ' + describe(ex), 4);
	}
	session.cancelLoginAttempt();
	let host = '';
	try {
		host = new URL(start.qrChallengeUrl).host;
	} catch (ex) {
		fail('check: Steam answered without a sign-in link.', 4);
	}
	if (qrcode) {
		qrcode.generate('https://' + host + '/', {small: true});
	}
	console.log(`check: ok. Node.js ${process.version}, the Steam libraries load, and Steam answered with a sign-in link on ${host}.`);
	console.log(qrcode ? 'check: the QR drawing above is a sample, not a sign-in.' : 'check: qrcode-terminal is missing, so the sign-in would show a link only.');
	process.exit(0);
}

function describe(err) {
	if (err && err.eresult !== undefined) {
		let name = String(SteamUser.EResult[err.eresult] || err.eresult);
		return err.message && err.message != name ? `${name} (${err.message})` : name;
	}
	return (err && err.message) || String(err);
}

async function main() {
	let options = parseArgs(process.argv.slice(2));
	if (options.check) {
		return selfCheck();
	}
	console.log(`CD key for Steam app ${options.appid}${options.appid == DEFAULT_APP ? ' (Grand Theft Auto V Legacy)' : ''}\n`);

	let refreshToken;
	try {
		refreshToken = await signIn(options.password);
	} catch (ex) {
		fail('Steam sign-in did not complete: ' + describe(ex));
	}

	console.log('Signed in. Asking Steam for the key ...');
	let key;
	try {
		key = await requestKey(refreshToken, options.appid);
	} catch (ex) {
		if (isSlowAnswer(ex)) {
			fail(`Steam did not give an answer for app ${options.appid} (${describe(ex)}). That is Steam being slow, not a refusal: run the command again in a minute.`);
		}
		if (ex.eresult !== undefined || /No key returned/.test(ex.message || '')) {
			fail(`Steam returned no CD key for app ${options.appid} on this account: ${describe(ex)}.\n` +
				'Either the account does not own the app, or this copy has no CD key.\n' +
				'For a game whose publisher activation uses this key (GTA V Legacy does), no key means Steam has not issued one to this account yet.\n' +
				'Nothing here can make one. First, in Valve\'s Steam client with the game installed there (Rockstar Support\'s own steps):\n' +
				'Library, right-click the game, Manage > CD Key; if it is empty, Properties... > Installed Files > Verify integrity of game files,\n' +
				'restart Steam and look again. If there is still no key, ask Steam Support.\n' +
				'For GTA V\'s "Activation Required" see kit/gamenative/README.md.');
		}
		fail('Could not get the key: ' + describe(ex));
	}

	console.log('\n    ' + key + '\n');
	console.log('Keep it to yourself: whoever redeems it first owns the activation.');
	if (options.appid == DEFAULT_APP) {
		console.log('\nRedeem it once in the Rockstar Games Launcher, signed in to the Rockstar account that is');
		console.log('linked to this Steam account: your picture at the top right, then Redeem Code.');
		console.log('The launcher is a Windows program (Steam is not needed for this step):');
		console.log('  ' + ROCKSTAR_LAUNCHER_URL);
		console.log('Rockstar\'s activation web page has refused Steam keys that the launcher then accepted.');
	}
	process.exit(0);
}

main().catch((ex) => fail('Unexpected error: ' + describe(ex)));
