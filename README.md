# RBAC Policy Engine

A Python CLI tool that simulates Role-Based Access Control (RBAC) policy evaluation, modeled after real enterprise IAM workflows.

## Why This Matters in IAM

RBAC is the foundation of access governance in every enterprise environment. This project demonstrates role assignment, permission inheritance, resource-scoped authorization, and automated access logging — core functions of tools like SailPoint, Okta, and Azure AD.

## Features

- JSON-driven policy config (users, roles, permissions, resources)
- CLI access evaluation with allow/deny plus reason
- Dual-layer check: role permissions AND resource-role binding
- Automatic audit log with timestamps

## Project Structure
```
rbac-policy-engine/
├── data/
│   └── policy.json       # Users, roles, permissions config
├── rbac/
│   ├── __init__.py
│   ├── engine.py         # Core access evaluation logic
│   └── loader.py         # Policy file loader and validator
├── logs/
│   └── access.log        # Auto-generated audit trail
├── main.py               # CLI entry point
└── requirements.txt
```

## Usage

Check if a user can perform an action on a resource:
```
python main.py check --user eddie --action delete --resource audit_logs
python main.py check --user alice --action write --resource reports
python main.py check --user charlie --action read --resource reports
```

Show a user's roles and permissions:
```
python main.py whoami --user eddie
```

## Concepts Demonstrated

- Least Privilege enforcement
- Role-to-permission inheritance
- Resource-scoped access control
- Access decision logging and audit trail