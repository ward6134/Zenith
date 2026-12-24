# Zenith

A study, focus and dopamine-detox app for Android, in **English and Arabic**. Zenith combines a Pomodoro timer, habits and rewards, detox tools, a journal, leaderboards and friend chats in one small app.

**Latest version:** 4.3 · **Download:** [latest release](https://github.com/ward6134/Zenith-Releases/releases/latest)

## Contents

- [Features](#features)
- [Permissions](#permissions)
- [Privacy](#privacy)
- [Tech stack](#tech-stack)
- [Project layout](#project-layout)
- [Building and releasing](#building-and-releasing)
- [Backend setup](#backend-setup)
- [Known limitations](#known-limitations)
- [Changelog](#changelog)
- [Roadmap](#roadmap)

## Features

### Focus timer
- Pomodoro cycle with focus, short break and long break.
- Presets (25/5 and 50/10) or custom lengths, and a chosen number of sessions before a long break.
- Built-in and custom subjects.
- Keeps running with the screen off.
- Focus minutes, XP and coins are credited every 5 minutes, so stopping early keeps your progress. One timer run counts as one session.
- A large, colored, high-priority notification: blue for focus, green for short breaks, purple for long breaks.
- Play your own audio files while you focus.

### App blocking
- Turn it on from the Detox page and choose which apps stay usable.
- Other apps are covered by a lock screen during focus.
- Breaks, pause and reset unlock everything.
- Zenith, the home screen, calls, alarms and Settings are never blocked.

### Habits and rewards
- Daily habits with a 12-week chain view.
- Easy, medium and hard quests, with editable goals.
- XP, levels, coins, streaks, streak freezes and badges.
- Surprise bonuses after completed focus sessions, with a one-time confetti burst.
- 24 wallpapers with full-screen preview and purchase confirmation.

### Detox
- 24-hour and 7-day challenges with milestones.
- Daily rules, slip tracking and a clean-day history.
- Urge surf: a 60-second breathing exercise, with trigger tracking and your own replacement ideas.

### Journal and study log
- Guided or freestyle entries with mood and history.
- Study log with daily average, best day and all-time total.

### Leaderboards
- Private groups joined with an invite code.
- Today and This week rankings.
- Share the invite code, or leave a leaderboard.

### Friends and chats
- Search people by part of their name, even if it contains emojis or fancy letters.
- Send, accept, decline and cancel friend requests.
- Direct messages and group chats.
- Add members to a group, or leave it.
- A message that fails to send stays in the text box.
- Chat backgrounds (colors, gradients or your photo) and bubble colors, on your device only.
- Share today's study time as a card.
- Crop profile pictures and backgrounds before using them.

### Account and sync
- Sign up with email and password; set a username and picture.
- Change your name or password, or delete your account.
- Cloud sync for progress, settings and theme. Journal sync is optional.

### Look and language
- Clean layout without card outlines, with icon tabs whose names slide out.
- Accent colors and a custom color picker, light, dark and AMOLED modes, fonts and corner roundness.
- Wallpapers or your own photo, with blur and dim.
- English and Arabic with instant switching and full right-to-left layout.
- On tablets, choose a fixed sidebar or a slide-out menu.

### Updates
- On opening, the app checks the public releases repository. If a newer version exists, it shows the changes and a download button.

## Permissions

| Permission | Why it is needed |
|---|---|
| Internet | Account, sync, leaderboards, chats and update check |
| Notifications | Timer and session alerts |
| Foreground service and wake lock | Keep the timer and music running |
| Vibrate | Session alerts |
| Usage access (optional) | See which app is open, for app blocking |
| Display over other apps (optional) | Show the blocking screen |

## Privacy

- Chats are **not encrypted**. Whoever manages the server can read them.
- Synced journal entries are stored as **plain text**. Keep journal sync off if that matters to you.
- Signed-in users can find other users by name, including their profile picture.
- The list of allowed apps stays on the device.

## Tech stack

- Kotlin, Jetpack Compose, Material 3
- Hilt and DataStore
- Supabase (accounts and PostgreSQL), called over plain HTTPS without an SDK
- Minimum Android 8.0 (API 26), target API 34

## Project layout

The repository holds the source as a zip file plus the build tools:

| Item | Purpose |
|---|---|
| `zenith.zip` | The app source |
| `apply_overrides.py`, `overrides/` | Project settings added at build time |
| `zenith.keystore` | Signing key for release builds |
| `.github/workflows/` | `build.yml` (debug) and `release.yml` (signed release) |

Inside the zip, under `app/src/main/java/app/zenith/`:

| Folder | Contents |
|---|---|
| `ui/` | Screens, navigation, theme and shared components |
| `game/` | XP, coins, habits, quests and study data |
| `timer/` | Timer, notification and app blocking |
| `net/` | Server calls, sync, chat and update check |
| `journal/`, `music/` | Journal and focus music |

Every visible text must exist in both `res/values/strings.xml` and `res/values-ar/strings.xml`.

## Building and releasing

1. Set these values in `overrides/en.xml`, each with `translatable="false"`: `supabase_url`, `supabase_key` (the **publishable** key only) and `update_repo` (for example `ward6134/Zenith-Releases`).
2. Upload the new `zenith.zip` to the repository.
3. In **Actions**, run the **release** workflow and download the APK.
4. Test it on a device.
5. In the public releases repository, create a release tagged with the version (for example `v4.2.1`), attach the APK and write the changes. For two languages, write English, then a line with `---`, then Arabic.

Keep the source repository private: it contains the signing key.

## Backend setup

The app needs a Supabase project with its tables and functions. The full initial database script is not part of this repository. The 3.9 additions are in `zenith_database_update.sql`, which should be kept with the project.

To reset a user's password, run this in the Supabase SQL Editor, only when they ask:

```sql
update auth.users
set encrypted_password = extensions.crypt('TEMP-PASSWORD', extensions.gen_salt('bf'))
where email = 'friend@example.com';
```

The user should change the temporary password right away.

## Known limitations

- Floating windows may get around app blocking.
- Battery savers can stop the timer and the block. Set Zenith's battery use to Unrestricted.
- If Android closes the app, the countdown resets, although credited minutes are kept.
- Android 14 allows swiping the timer notification away; it returns while the timer runs.
- There are no message notifications yet.

## Changelog

### 4.3
- Added chat backgrounds and bubble colors, the study card and picture cropping.

### 4.2.1
- Fixed the screen moving too far up when the keyboard opens.

### 4.2
- Added app blocking during focus sessions.

### 4.1
- Added the in-app update popup.
- Redesigned the timer notification and made it high priority.

### 4.0
- Cleaner design without card outlines.
- Softer buttons, chips and text fields.
- More icon tabs, larger timer, page fade transitions.

### 3.9.2
- Fixed the tablet sidebar setting not saving, and added a scrollbar.
- Fixed 5-minute credits counting as separate sessions and shrinking the final reward.
- Fixed leaderboard uploads that could be rejected.

### 3.9.1
- Added 5-minute progress credits and the tablet sidebar option.
- Confetti plays once.

### 3.9
- Added name search, cancelling friend requests, adding group members and leaving leaderboards.

### 3.8.2
- Added icon tabs for Chats and Friends.
- Added wallpaper preview and purchase confirmation.

### 3.8.1
- Fixed lost text and hidden errors when a message failed to send.
- Fixed inappropriate Arabic wording on the empty chats screen.

### 3.8
- Added friends, direct messages and group chats.
- Earlier versions built the timer, habits, detox, journal, study log, rewards, themes, Arabic support, accounts, sync and leaderboards.

## Roadmap

| Version | Planned |
|---|---|
| 4.4 | Profiles with level, XP and study time; online status |
| 4.5 | Group picture, name and description; group chats from a leaderboard; deleting chats |
| 4.6 | Replying to one or several messages; message notifications |
| 4.7 | Photos, voice messages and video |

Later: journal encryption with sync on by default.
