---
title: SSH & Telnet Remote
description: "Support for SSH & Telnet Remote on iPhone, iPad and Mac — what the app does, free vs Pro, restoring purchases and FAQ."
---

**SSH & Telnet Remote** is an SSH and Telnet client for iPhone, iPad and Mac, published by Stream Studio.

## What the app does

- Connect to your servers over **SSH** with a password, a key (ed25519, ECDSA, RSA, Secure Enclave, passphrase-protected keys) or two-factor (keyboard-interactive) prompts.
- Verify server host keys and warn you when a key changes.
- Connect to older equipment over **Telnet**.
- Work in several sessions at once with tabs and split view, an extra key row, snippets and port forwarding.
- Browse and transfer files with **SFTP**.
- Lock the app with Face ID or Touch ID, and optionally sync your hosts and snippets with iCloud.

:::caution[Telnet is not encrypted]
Telnet sends everything, including passwords, in clear text over the network. Use it only on networks you trust, and prefer SSH whenever the device supports it.
:::

## Free vs Pro

The app is free to download and use. The free version includes:

- up to **2 saved hosts**;
- **1 generated ed25519 key**;
- SSH and Telnet sessions with the default theme.

**Pro** (subscription or one-time purchase, through the App Store) unlocks:

- unlimited hosts;
- full key management: more keys, importing keys, other key types and Secure Enclave keys;
- port forwarding, snippets, themes, split view and SFTP.

## Restore your purchases

If you already bought Pro (for example on a new device, or after reinstalling), open **Settings › About › Restore purchases**, or tap **Restore** on the Pro screen. Use the same Apple Account you bought Pro with.

To change or cancel a subscription, use your Apple Account subscription settings (on iPhone: **Settings › your name › Subscriptions**).

## FAQ

### Are my private keys sent anywhere?

No. Private keys are created or imported on your device and stored only in its **Keychain** (optionally in the Secure Enclave). They are never sent to Stream Studio and are never synced, not even with iCloud.

### Where are my passwords stored?

Server passwords are stored in your device's **Keychain**. They are never sent to Stream Studio and are not synced.

### Is iCloud required?

No. iCloud sync is **optional and off by default**. If you turn on **Settings › Sync hosts & snippets with iCloud**, your hosts and snippets are synced through your private iCloud account. Keys and passwords stay on each device: on another device, hosts that use a key ask for a password until you add a key there.

### Does Stream Studio see my servers or commands?

No. Connections go directly from your device to the servers you add. See the [privacy policy](/en/sshremote/privacy/).

## Contact

Questions, bugs or feature requests: [contact us](https://stream.studio/contact-us/).
