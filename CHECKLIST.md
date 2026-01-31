# Email Distribution System - Migration Checklist

## Pre-Deployment Checks

### DocType Changes
- [x] Client Distribution List - CC field changed from Data to Text
  - Location: `/apps/avalonplus/avalon_plus/doctype/client_distribution_list/client_distribution_list.json`
  - Change: `"fieldtype": "Data"` → `"fieldtype": "Text"`
  - Reason: Remove 150 character limit

### JavaScript Files
- [x] Created email_distribution.js with CommunicationComposer monkey-patch
  - Location: `/apps/avalonplus/public/js/email_distribution.js`
  - Features:
    - Extends CommunicationComposer class
    - Adds Distribution List field to email dialog
    - Filters by reference_doctype (Case/Intake)
    - Auto-fills To, CC, BCC, From fields
    - Proper field alignment (From and To in same row)

### Configuration Changes
- [x] Updated avalonplus.bundle.js
  - Added: `import './email_distribution.js';`
  - Location: `/apps/avalonplus/public/js/avalonplus.bundle.js`

- [x] Updated hooks.py
  - Removed Email from doctype_js hook
  - Reason: Uses global bundle loading instead

### Build & Cache
- [x] Executed: `bench build --app avalonplus`
- [x] Executed: `bench clear-cache`
- [x] Executed: `bench migrate` (if needed)

## Post-Deployment Testing

### Functional Tests
- [ ] Open a Case document
  - [ ] Click "New Email" button
  - [ ] Verify Distribution List field appears below "To" field
  - [ ] Click Distribution List dropdown
  - [ ] Verify only "Case" reference_doctype lists appear
  - [ ] Select a Case distribution list
  - [ ] Verify To, CC, BCC, From fields auto-fill
  - [ ] Verify success message appears

- [ ] Open an Intake document
  - [ ] Click "New Email" button
  - [ ] Verify Distribution List field appears below "To" field
  - [ ] Click Distribution List dropdown
  - [ ] Verify only "Intake" reference_doctype lists appear
  - [ ] Select an Intake distribution list
  - [ ] Verify To, CC, BCC, From fields auto-fill

### UI/UX Tests
- [ ] From and To fields are aligned at same height
- [ ] Distribution List field is full width below To
- [ ] Field ordering: From | To (same row) → Distribution List (full row)
- [ ] No JavaScript errors in browser console
- [ ] Dialog opens and closes without issues

### Backward Compatibility
- [ ] Other email sending functionality still works
- [ ] Case and Intake documents still function normally
- [ ] Communication history still displays correctly
- [ ] Other doctype functionality unaffected

## Rollback Plan

If issues occur, rollback by:

1. Restore CC field to "Data" type in client_distribution_list.json
2. Remove email_distribution.js import from avalonplus.bundle.js
3. Restore hooks.py (re-add Email doctype_js if using that approach)
4. Run: `bench build --app avalonplus && bench clear-cache && bench migrate`
5. Reload browser

## Notes

- Distribution List filtering requires reference_doctype field to be populated in distribution list records
- Email accounts must be configured for the From field to populate correctly
- System auto-detects document type (Case/Intake) and applies appropriate filtering
- Changes are non-destructive and preserve existing functionality
