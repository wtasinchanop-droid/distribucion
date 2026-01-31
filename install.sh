#!/bin/bash
# Email Distribution System - Installation Script
# Run this script to set up the email distribution system

set -e

echo ""
echo "============================================"
echo "Email Distribution System - Installation"
echo "============================================"
echo ""

# Check if we're in the right directory
if [ ! -f "bench" ]; then
    echo "Error: Must run from frappe-bench directory"
    echo "Usage: cd /workspace/development/frappe-bench && bash ../migraciones/correo_migracion/install.sh"
    exit 1
fi

echo "Step 1: Building Avalonplus application..."
bench build --app avalonplus
echo "✓ Build complete"
echo ""

echo "Step 2: Running database migrations..."
bench migrate
echo "✓ Migrations complete"
echo ""

echo "Step 3: Clearing cache..."
bench clear-cache
echo "✓ Cache cleared"
echo ""

echo "Step 4: Checking configuration..."
if grep -q "import './email_distribution.js'" apps/avalonplus/avalonplus/public/js/avalonplus.bundle.js; then
    echo "✓ email_distribution.js is properly imported in bundle"
else
    echo "⚠ Warning: email_distribution.js import not found in bundle"
fi
echo ""

echo "============================================"
echo "✅ Installation Complete!"
echo "============================================"
echo ""
echo "Next steps:"
echo "1. Refresh your browser (Ctrl+F5)"
echo "2. Open a Case or Intake document"
echo "3. Click 'New Email' to see the Distribution List field"
echo ""
echo "For testing checklist, see: CHECKLIST.md"
echo "For technical details, see: TECHNICAL_DETAILS.md"
echo ""
