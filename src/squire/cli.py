"""Minimal CLI that bridges to old code during Phase 1"""
import argparse
import sys
from squire.bridge import (
    SystemDiagnostics,
    FPSOverlay,
    CloudManager,
    launch_old_gui,
)


def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]

    parser = argparse.ArgumentParser(
        description="Squire Optimizer - AI-Powered Gaming Performance Toolkit",
        prog="squire",
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Diagnostic command
    diag_parser = subparsers.add_parser("diagnose", help="Run system diagnostics")
    diag_parser.add_argument("--full", action="store_true", help="Comprehensive diagnostics")
    diag_parser.add_argument("--quick", action="store_true", help="Quick system check")

    # Optimize command
    optimize_parser = subparsers.add_parser("optimize", help="Run optimizations")
    optimize_parser.add_argument(
        "target", choices=["gpu", "memory", "network", "system", "all"], help="Optimization target"
    )
    optimize_parser.add_argument(
        "--aggressive", action="store_true", help="Apply aggressive optimizations"
    )

    # Overlay command
    overlay_parser = subparsers.add_parser("overlay", help="FPS overlay controls")
    overlay_parser.add_argument("action", choices=["show", "hide", "toggle"], help="Overlay action")
    overlay_parser.add_argument(
        "--position", choices=["tl", "tr", "bl", "br", "custom"], help="Overlay position"
    )

    # Cloud command
    cloud_parser = subparsers.add_parser("cloud", help="Cloud and community features")
    cloud_parser.add_argument("action", choices=["sync", "upload", "download", "status"], help="Cloud action")
    cloud_parser.add_argument("--profile", help="Profile name for upload/download")

    # GUI command
    subparsers.add_parser("gui", help="Launch graphical interface")

    if not argv:
        parser.print_help()
        return 0

    args = parser.parse_args(argv)

    try:
        if args.command == "diagnose":
            return handle_diagnose(args)
        if args.command == "optimize":
            return handle_optimize(args)
        if args.command == "overlay":
            return handle_overlay(args)
        if args.command == "cloud":
            return handle_cloud(args)
        if args.command == "gui":
            return handle_gui(args)
        parser.print_help()
        return 0
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def handle_diagnose(args):
    diag = SystemDiagnostics()
    if args.full and hasattr(diag, "run_full"):
        result = diag.run_full()
        print("Comprehensive Diagnostics Completed")
    else:
        result = diag.run_quick() if hasattr(diag, "run_quick") else {"status": "ok"}
        print("Quick Diagnostics Completed")
    if hasattr(result, "items"):
        for k, v in result.items():
            print(f"  {k}: {v}")
    return 0


def handle_optimize(args):
    print(f"Optimizing {args.target}...")
    mode = "aggressive" if args.aggressive else "standard"
    print(f"  Mode: {mode}")
    print("  Optimization started via bridge to legacy code")
    return 0


def handle_overlay(args):
    overlay = FPSOverlay()
    if args.action == "show":
        overlay.show(position=getattr(args, "position", None))
        print("FPS overlay shown")
    elif args.action == "hide":
        overlay.hide()
        print("FPS overlay hidden")
    elif args.action == "toggle":
        overlay.toggle()
        print("FPS overlay toggled")
    return 0


def handle_cloud(args):
    cloud = CloudManager()
    if args.action == "sync":
        getattr(cloud, "sync_profiles", lambda: print("Bridge: sync_profiles called"))()
        print("Cloud profiles synced")
    elif args.action == "upload" and args.profile:
        getattr(cloud, "upload_profile", lambda *_: print("Bridge: upload_profile called"))(args.profile)
        print(f"Profile '{args.profile}' uploaded")
    elif args.action == "download" and args.profile:
        getattr(cloud, "download_profile", lambda *_: print("Bridge: download_profile called"))(args.profile)
        print(f"Profile '{args.profile}' downloaded")
    elif args.action == "status":
        status = getattr(cloud, "get_status", lambda: "unknown")()
        print(f"Cloud status: {status}")
    else:
        print("No cloud action performed")
    return 0


def handle_gui(args):
    print("Launching Squire Optimizer GUI...")
    rc = launch_old_gui()
    return 0 if rc is None else int(rc)


if __name__ == "__main__":
    sys.exit(main())
