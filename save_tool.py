"""
Save Tool - Core Module
No GUI, pure functions. Can be imported by GUI and CLI modules.
"""

import msgpack
import json
import base64
import shutil
from pathlib import Path

OFFSET = 250724


def encode_sv(v):
    """value -> sv_ prefix + base64"""
    return "sv_" + base64.b64encode(str(v).encode("utf-8")).decode("utf-8")


def decode_sv(v):
    """sv_ value -> strip prefix -> base64 decode"""
    if not isinstance(v, str) or not v.startswith("sv_"):
        return v
    try:
        return base64.b64decode(v[3:]).decode("utf-8")
    except Exception:
        return v


def real_to_sv(real_value):
    """real value + OFFSET -> sv_ format"""
    try:
        return encode_sv(int(real_value) + OFFSET)
    except (ValueError, TypeError):
        return str(real_value)


def sv_to_real(sv_value):
    """sv_ -> decode - OFFSET -> real value"""
    try:
        raw = decode_sv(sv_value)
        return str(int(raw) - OFFSET)
    except (ValueError, TypeError):
        return raw


def decode_all(obj):
    """Recursive decode: sv_xxx -> raw number (base64 only, no offset)"""
    if isinstance(obj, dict):
        return {k: decode_all(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [decode_all(x) for x in obj]
    elif isinstance(obj, str) and obj.startswith("sv_"):
        raw = decode_sv(obj)
        try:
            return int(raw)
        except ValueError:
            return raw
    return obj


def encode_all(obj):
    """Recursive encode: integer -> sv_ prefix"""
    if isinstance(obj, dict):
        return {k: encode_all(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [encode_all(x) for x in obj]
    elif isinstance(obj, bool):
        return obj
    elif isinstance(obj, int):
        return encode_sv(obj)
    elif isinstance(obj, float):
        return encode_sv(int(obj))
    return obj


def unpack_file(filename):
    """.dsav -> .json"""
    p = Path(filename)
    if not p.exists():
        raise FileNotFoundError(str(p))
    if not p.with_suffix(".bak").exists():
        try:
            shutil.copy2(p, p.with_suffix(".bak"))
        except Exception:
            pass
    with open(p, "rb") as f:
        data = msgpack.unpackb(f.read(), raw=False, strict_map_key=False)
    data = decode_all(data)
    out = p.with_suffix(".json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return str(out)


def pack_file(filename):
    """.json -> .dsav"""
    p = Path(filename)
    if not p.exists():
        raise FileNotFoundError(str(p))
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    data = encode_all(data)
    out = p.with_suffix(".dsav")
    with open(out, "wb") as f:
        f.write(msgpack.packb(data, use_bin_type=True))
    return str(out)


"""

if __name__ == "__main__":
    while True:
        # Display menu options to the user
        print("1. unpack")            # Unpack a .dsav file to JSON
        print("2. pack")              # Pack a JSON file back to .dsav
        print("3. decode sv_ value")  # Decode a single encoded sv_ value
        print("4. encode sv_ value")  # Encode a number into sv_ format
        print("q. quit")              # Quit the program

        # Get the user's choice and remove leading/trailing whitespace
        choice = input("choose (1/2/3/4/q): ").strip()

        # Option 1: Unpack a save file
        if choice == "1":
            filename = input("input .dsav filename: ").strip()
            try:
                # Call unpack_file function and display the resulting JSON
                print("unpacked:", unpack_file(filename))
            except Exception as e:
                # Print error if unpacking fails
                print("unpack failed:", e)

        # Option 2: Pack a JSON file back into save format
        elif choice == "2":
            filename = input("input .json filename: ").strip()
            try:
                # Call pack_file function and display the resulting .dsav filename
                print("packed:", pack_file(filename))
            except Exception as e:
                # Print error if packing fails
                print("pack failed:", e)

        # Option 3: Decode a single sv_ encoded value
        elif choice == "3":
            text = input("input sv_ value: ").strip()
            try:
                # Call decode_sv function and display the decoded number
                print("decoded:", decode_sv(text))
            except Exception as e:
                # Print error if decoding fails
                print("decode failed:", e)

        # Option 4: Encode a number into sv_ format
        elif choice == "4":
            text = input("input number: ").strip()
            try:
                # Call encode_sv function and display the encoded sv_ string
                print("encoded:", encode_sv(text))
            except Exception as e:
                # Print error if encoding fails
                print("encode failed:", e)

        # Option 'q': Quit the program
        elif choice.lower() == "q":
            break
"""