import argparse
from rbac.loader import load_policy
from rbac.engine import evaluate_access, get_user_permissions

def main():
    parser = argparse.ArgumentParser(
        description="RBAC Policy Engine — evaluate user access requests"
    )
    subparsers = parser.add_subparsers(dest="command")

    check = subparsers.add_parser("check", help="Check if a user can perform an action on a resource")
    check.add_argument("--user", required=True, help="Username")
    check.add_argument("--action", required=True, help="Action (e.g. read, write, delete)")
    check.add_argument("--resource", required=True, help="Resource (e.g. audit_logs, codebase)")

    whoami = subparsers.add_parser("whoami", help="Show a user's roles and permissions")
    whoami.add_argument("--user", required=True, help="Username")

    args = parser.parse_args()
    policy = load_policy()

    if args.command == "check":
        result = evaluate_access(policy, args.user, args.action, args.resource)
        print("\nResult:", "✅ ACCESS GRANTED" if result else "❌ ACCESS DENIED")

    elif args.command == "whoami":
        if args.user not in policy["users"]:
            print(f"User '{args.user}' not found in policy.")
        else:
            perms, roles = get_user_permissions(policy, args.user)
            print(f"\nUser:        {args.user}")
            print(f"Roles:       {', '.join(roles) if roles else 'None'}")
            print(f"Permissions: {', '.join(sorted(perms)) if perms else 'None'}")

    else:
        parser.print_help()

if __name__ == "__main__":
    main()