<h2 align="center">⚠️ WARNING ⚠️</h2>

<p align="center">
  <strong>Do not use RiftWii-HM as your main Wii launcher.</strong><br>
  This fork is for study, research, and testing experimental features. Changes here may be unfinished or unstable.
</p>

<p align="center">
  For everyday use, <a href="https://github.com/KakarottoCake/Riftwii/releases/latest"><strong>download the latest official RiftWii release</strong></a>
  from <a href="https://github.com/KakarottoCake/Riftwii">KakarottoCake’s upstream project</a>.
</p>

## What’s only in RiftWii-HM?

These features are available on this fork’s `main` branch and have yet to reach
[official RiftWii](https://github.com/KakarottoCake/Riftwii/tree/main).
[Compare the two branches](https://github.com/KakarottoCake/Riftwii/compare/main...Haisom:main).

### Transfer files without leaving RiftWii

Select **FTP** on Home to start or stop the server. Copy files to or from
the SD card or a FAT32 USB drive while you browse. Open **Settings → Online →
FTP server → Live activity** to see the current file, connected devices and
the number and size of completed transfers. FTP stops before a game starts.

**Use a trusted network.** With FTP running, the default settings let anyone
on your network read, replace or delete shared files without a password.
[Set up FTP and control access](docs/GUIDE.md#transfer-files-over-ftp).

<p align="center">
  <img src="docs/images/hm/ftp-live.png" width="768" height="432" alt="Live activity shows two completed files and a third file downloading at 52% in a Dolphin test with example addresses.">
</p>

### Keep SD saves available with a single-file mod

When a game switches programs, it can lose access to saves stored on the SD
card. RiftWii-HM loads the mod first so the game can keep using the same save
folder. This let a Wii correctly read AND load saves from SD EmuNAND with one mod on. Without this fix, games will read SD EmuNAND saves to some level but will stop reading and writing to SD eventually, causing load issues on SD EmuNAND like in Metroid Prime Trilogy (Loads NAND save instead of SD EmuNAND).

This applies to games launched from SD or USB with **Emulated NAND** on the
SD card. The mod must be a single XML file on the card containing only
memory patches. Packs that load extra files or replace saves don’t qualify.
[Choose the save folder](docs/GUIDE.md#one-emulated-nand-for-every-game).

<p align="center">
  <img src="docs/images/hm/sd-saves.png" width="768" height="432" alt="RiftWii’s test game in Dolphin with one mod active and Emulated NAND selected. The save folder is sd:/nands/01.">
</p>
