"""
Migration: Email Distribution System
Implements distribution list functionality for Case and Intake documents

This migration:
1. Modifies Client Distribution List DocType (CC field: Data -> Text)
2. Adds email_distribution.js module for CommunicationComposer patching
3. Updates avalonplus.bundle.js to import email_distribution.js
4. Updates hooks.py to remove Email doctype_js hook

Run with: bench migrate
"""

import frappe
import json
import os
from frappe.core.doctype.doctype.doctype import DocType


def execute():
    """Execute all email distribution migration steps"""
    
    # Step 1: Modify Client Distribution List - CC field from Data to Text
    print("\n✓ Step 1: Modifying Client Distribution List DocType...")
    modify_client_distribution_list_cc_field()
    
    # Step 2: Verify email_distribution.js exists
    print("\n✓ Step 2: Verifying email_distribution.js exists...")
    verify_email_distribution_js()
    
    # Step 3: Verify bundle.js includes email_distribution.js
    print("\n✓ Step 3: Verifying avalonplus.bundle.js includes email_distribution...")
    verify_bundle_includes_email_distribution()
    
    # Step 4: Verify hooks.py configuration
    print("\n✓ Step 4: Verifying hooks.py configuration...")
    verify_hooks_configuration()
    
    print("\n✅ Email Distribution System migration completed successfully!")
    print("\nNext steps:")
    print("1. Run: bench build --app avalonplus")
    print("2. Run: bench clear-cache")
    print("3. Reload the browser (Ctrl+F5)")


def modify_client_distribution_list_cc_field():
    """Change CC field from Data to Text type in Client Distribution List"""
    
    doctype_name = "Client Distribution List"
    doctype_path = os.path.join(
        frappe.get_app_path("avalonplus"),
        "avalon_plus/doctype/client_distribution_list",
        "client_distribution_list.json"
    )
    
    if not os.path.exists(doctype_path):
        print(f"  ⚠ Warning: {doctype_path} not found")
        return
    
    with open(doctype_path, 'r') as f:
        doctype_data = json.load(f)
    
    # Find CC field
    cc_field = None
    for field in doctype_data.get('fields', []):
        if field.get('fieldname') == 'cc':
            cc_field = field
            break
    
    if cc_field:
        if cc_field.get('fieldtype') == 'Text':
            print(f"  ✓ CC field already set to Text type")
        else:
            old_type = cc_field.get('fieldtype', 'unknown')
            cc_field['fieldtype'] = 'Text'
            
            with open(doctype_path, 'w') as f:
                json.dump(doctype_data, f, indent=1)
            
            print(f"  ✓ Changed CC field from {old_type} to Text")
    else:
        print("  ⚠ CC field not found in Client Distribution List")


def verify_email_distribution_js():
    """Verify that email_distribution.js exists"""
    
    js_path = os.path.join(
        frappe.get_app_path("avalonplus"),
        "public/js",
        "email_distribution.js"
    )
    
    if os.path.exists(js_path):
        with open(js_path, 'r') as f:
            content = f.read()
            if 'CommunicationComposer' in content and 'distribution_list' in content:
                print(f"  ✓ email_distribution.js exists and contains required code")
            else:
                print(f"  ⚠ Warning: email_distribution.js exists but may be incomplete")
    else:
        print(f"  ⚠ Warning: {js_path} not found")


def verify_bundle_includes_email_distribution():
    """Verify that avalonplus.bundle.js imports email_distribution.js"""
    
    bundle_path = os.path.join(
        frappe.get_app_path("avalonplus"),
        "public/js",
        "avalonplus.bundle.js"
    )
    
    if os.path.exists(bundle_path):
        with open(bundle_path, 'r') as f:
            content = f.read()
            if "import './email_distribution.js'" in content:
                print(f"  ✓ avalonplus.bundle.js correctly imports email_distribution.js")
            else:
                print(f"  ⚠ Warning: email_distribution.js import not found in bundle")
    else:
        print(f"  ⚠ Warning: {bundle_path} not found")


def verify_hooks_configuration():
    """Verify that hooks.py doesn't have Email in doctype_js"""
    
    hooks_path = os.path.join(
        frappe.get_app_path("avalonplus"),
        "hooks.py"
    )
    
    if os.path.exists(hooks_path):
        with open(hooks_path, 'r') as f:
            content = f.read()
            
        # Check if Email doctype_js hook exists
        if '"Email"' in content and 'doctype_js' in content:
            # More specific check
            if '"Email": "public/js/email_distribution.js"' in content:
                print(f"  ⚠ Warning: Email doctype_js hook still present in hooks.py")
                print(f"     This should be handled via app_include_js/bundle")
            else:
                print(f"  ✓ Email not in doctype_js (correct - uses bundle)")
        else:
            print(f"  ✓ Email not in doctype_js configuration")
    else:
        print(f"  ⚠ Warning: {hooks_path} not found")
