import os
import sys
from pathlib import Path

try:
    import inquirer
except ImportError:
    print("ERROR: install ; inquirer ;")
    sys.exit(1)

DEFAULT_PATH = Path.home() / "Downloads" / "Git" / "sway-dotfiles"
WM_NAMES = [
    "sway",
    "hypr"
]
BAR_NAME = "waybar"


def main():
    config_dir = Path.home() / ".config"
    config_dir.mkdir(exist_ok=True)

    if len(sys.argv) > 1:
        links_path = Path(sys.argv[1])
    else:
        links_path = DEFAULT_PATH

    if not links_path.exists():
        print(f"\nERROR: path does not exist: {links_path}")
        sys.exit(1)

    questions = [
        inquirer.Confirm(
            "create_backup",
            message="Create ; .bak ; files?",
            default=False
        )
    ]
    answers = inquirer.prompt(questions)

    if not answers:
        print("\nCancelled")
        sys.exit(0)

    create_backup = answers["create_backup"]

    questions = [
        inquirer.Checkbox(
            "wm_variants",
            message="Select wms (space to toggle, enter to confirm)",
            choices=WM_NAMES,
            default=[],
        )
    ]
    answers = inquirer.prompt(questions)

    if not answers or not answers["wm_variants"]:
        print("\nNo wms selected")
        sys.exit(0)

    wms = answers["wm_variants"]

    wms.append(BAR_NAME)

    print("\n" + "=" * 50)
    print("SYMLINKING...")
    print("=" * 50 + "\n")

    for name in wms:
        try:
            src = links_path / name
            dst = config_dir / name
    
            # // TODO: fix this
            if dst.exists() or dst.is_symlink():
                if create_backup:
                    backup_path = Path(str(dst) + ".bak")
                    if backup_path.exists():
                        os.system(f"rm -rf '{backup_path}'")
                    dst.rename(backup_path)
                    print("backed up")
                else:
                    if dst.is_symlink() or dst.is_file():
                        dst.unlink()
                    else:
                        os.system(f"rm -rf '{dst}'")
                    print("removed")
    
            os.symlink(src, dst)
            print("SUCCESS: linked")
        except Exception:
            print("ERROR: linking")

    print("\n" + "=" * 50)
    print("DONE!")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nCancelled")
        sys.exit(0)
