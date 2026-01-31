# Email Distribution System - Quick Reference

## Installation

```bash
cd /workspace/development/frappe-bench

# 1. Build the application
bench build --app avalonplus

# 2. Run migrations
bench migrate

# 3. Clear cache
bench clear-cache

# 4. Refresh browser (Ctrl+F5)
```

## What Was Changed

| Component | Change | File |
|-----------|--------|------|
| **CC Field** | Data → Text (remove 150 char limit) | `client_distribution_list.json` |
| **Email Dialog** | Add Distribution List field | `email_distribution.js` (NEW) |
| **Bundle** | Include email_distribution.js | `avalonplus.bundle.js` |
| **Hooks** | Remove Email from doctype_js | `hooks.py` |

## How It Works

```
┌─────────────────────────────────────────────────────┐
│ User opens Case or Intake document                   │
└────────────────────┬────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────┐
│ Clicks "New Email" button                            │
└────────────────────┬────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────┐
│ Email dialog opens with Distribution List field      │
│                                                     │
│ From:                      To:                       │
│ [─────────────────]  [─────────────────]             │
│                                                     │
│ Distribution List:                                   │
│ [─────────────────────────────────────]     [∨]      │
│                                                     │
└────────────────────┬────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────┐
│ User selects a Distribution List from dropdown       │
│ • Only Case/Intake lists shown (auto-filtered)       │
└────────────────────┬────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────┐
│ Fields auto-populate:                                │
│ • To:   filled from distribution list                │
│ • CC:   filled from distribution list                │
│ • BCC:  filled from distribution list                │
│ • From: filled from distribution list                │
└────────────────────┬────────────────────────────────┘
                     │
                     ↓
┌─────────────────────────────────────────────────────┐
│ User clicks "Send"                                   │
│ Email sent to all recipients in distribution list    │
└─────────────────────────────────────────────────────┘
```

## Key Features

✅ **Auto-Detection:** Automatically detects Case vs Intake  
✅ **Smart Filtering:** Only shows relevant distribution lists  
✅ **Auto-Fill:** One click to populate all recipient fields  
✅ **No Limit:** Unlimited CC field length  
✅ **Preserved:** Other email functionality unchanged  

## File Locations

### Migration Files
```
/workspace/development/migraciones/correo_migracion/
├── README.md                    ← Start here
├── CHECKLIST.md                 ← Testing guide
├── TECHNICAL_DETAILS.md         ← Architecture details
├── QUICK_REFERENCE.md           ← This file
└── email_distribution_migration.py
```

### App Files
```
apps/avalonplus/
├── public/js/
│   ├── email_distribution.js           ← NEW
│   └── avalonplus.bundle.js            ← MODIFIED
├── avalon_plus/doctype/
│   └── client_distribution_list/
│       └── client_distribution_list.json  ← MODIFIED (CC field)
└── hooks.py                             ← MODIFIED
```

## Testing Checklist

**Case Document:**
- [ ] Open Case document
- [ ] New Email → Distribution List dropdown appears
- [ ] Only "Case" lists shown
- [ ] Select list → fields auto-fill
- [ ] Send works correctly

**Intake Document:**
- [ ] Open Intake document
- [ ] New Email → Distribution List dropdown appears
- [ ] Only "Intake" lists shown
- [ ] Select list → fields auto-fill
- [ ] Send works correctly

**UI:**
- [ ] From and To fields aligned horizontally
- [ ] Distribution List field full width below
- [ ] No console errors
- [ ] Smooth dropdown interaction

## Support

If something goes wrong:
1. Check browser console (F12) for errors
2. Verify distribution lists have `reference_doctype` filled
3. Clear browser cache completely (Shift+Ctrl+Delete)
4. Try incognito/private window to rule out cache issues
5. Check Frappe logs: `tail -f sites/logs/bench.log`

## Rollback

If needed to revert:
```bash
# Restore files from git or backup
git checkout -- apps/avalonplus/

# Rebuild and clear cache
bench build --app avalonplus && bench clear-cache
```

---

**Migration Version:** 1.0  
**Date:** January 2026  
**Framework:** Frappe v14.x  
**App:** Avalonplus  
**Status:** ✅ Ready for Production
