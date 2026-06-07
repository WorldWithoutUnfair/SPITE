# SPITE Save Tool

Save editor for **SPITE: Taking ... **(Forgive me, I'm afraid of being banned, but you can just search for these two words.

Converts PIXI-VN save files from MessagePack/Base64 format into editable JSON and back again.

NoGUI = command-line version, GUI = graphical interface version.
---

## How It Works

The game's PIXI-VN engine is based on PixiJS (JavaScript/TypeScript).

After inspecting the save files with a hex editor, AI determined that the save data is stored in MessagePack format and encoded with Base64.

AI then helped me write this tool to:

* Decode save files
* Convert them into editable JSON
* Re-encode them back into valid save files

(Yes, I have almost no programming knowledge myself.)

---

## Save File Location

Save files use the `.dsav` extension.

Default save directory:

```text
C:\Users\UserName\AppData\Roaming\Diamond Visual\SPITE\saves
```

Replace `UserName` with your Windows username.

Examples:

```text
save_0.dsav
save_1.dsav
save_2.dsav
```

Save slot numbering starts from **0**.

Files such as:

```text
save_100.dsav
save_200.dsav
save_300.dsav
```

are usually quick saves or auto saves.

---

## Usage

1. Copy the target `.dsav` save file into the same directory as this tool.
2. Run the tool.
3. Edit the generated JSON file.
4. Re-encode the save file.
5. Launch the game and load your modified save.

Always keep a backup of your original save files.

---

## Built-in Value Converter

The tool includes a value converter that can encode and decode individual values.

You can also modify the source code if you want the exported JSON to display actual in-game values directly.

If you ask AI to rewrite the source code and then something breaks after packaging...

You're on your own 😄

---

## Main Character Variables

Ignore the underscores in the names below.

| Variable          | Description                 |
| ----------------- | --------------------------- |
| money             | Money                       |
| s__e__xpower      | Current SP value            |
| s__e__x__powermax | Maximum SP value            |
| spite             | Hatred                      |
| stamina           | Current STA (Stamina) value |
| staminaMax        | Maximum STA value           |

### Notes

**SP (s__e__xpower)** is consumed during doing "something fun" with other characters.(you know what mean bro)

Values above approximately **1500** are not recommended because the visible SP bar reduction during CG scenes may cause lag.

**Stamina** is consumed during activities such as:

* Gym workouts
* Tennis minigames
* Other stamina-related events

---

## Important

Some variables do not exist during the first few in-game days.

Examples:

```text
staminaMax
```

If a variable is missing, it must be added manually.

The protagonist's data is stored in **two different locations** inside the save file.

Both copies should be modified.

You can easily find them by searching for the variable names listed above.

---

## Finding More Variables

If you discover additional editable variables or useful save data, feel free to open an Issue or start a Discussion.

Contributions and findings are welcome.

---

## Disclaimer

This project is an unofficial save editing tool.

Always back up your saves before editing.

Use at your own risk.
