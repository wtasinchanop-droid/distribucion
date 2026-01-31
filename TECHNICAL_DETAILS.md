# Email Distribution System - Technical Details

## Overview
Sistema de listas de distribución automáticas para envío de correos desde documentos Case e Intake. El sistema auto-detecta el tipo de documento y filtra las listas disponibles, permitiendo auto-llenar destinatarios, CC, BCC y remitente con un clic.

## Architecture

```
User Action (Case/Intake → New Email)
        ↓
CommunicationComposer initialized
        ↓
Monkey-patch adds Distribution List field
        ↓
User selects distribution list
        ↓
System filters by reference_doctype
        ↓
Frappe API fetches distribution record
        ↓
Dialog fields auto-populated (To, CC, BCC, From)
        ↓
User sends email
```

## File Structure

```
/migraciones/correo_migracion/
├── README.md                           # This documentation
├── CHECKLIST.md                        # Testing and deployment checklist
├── TECHNICAL_DETAILS.md                # This file
├── email_distribution_migration.py     # Migration script
└── backup/
    ├── client_distribution_list.json.backup
    ├── email_distribution.js
    └── avalonplus.bundle.js
```

## Modified Files

### 1. client_distribution_list.json
**Path:** `apps/avalonplus/avalon_plus/doctype/client_distribution_list/client_distribution_list.json`

**Change:**
```json
{
  "fieldname": "cc",
  "fieldtype": "Text",          // Changed from "Data"
  "label": "CC"
}
```

**Impact:**
- CC field now unlimited length (instead of default 140 characters for "Data" type)
- Allows multiple email addresses with longer total length

### 2. email_distribution.js
**Path:** `apps/avalonplus/public/js/email_distribution.js`

**Key Components:**

#### Monkey-Patch Pattern
```javascript
frappe.views.CommunicationComposer = class extends OriginalCommunicationComposer {
  constructor(opts) {
    super(opts);
    this.reference_doctype = opts.doc?.doctype;
  }
}
```

#### Field Injection
```javascript
get_fields() {
  const fields = super.get_fields();
  // Add Column Break for From/To alignment
  // Add Section Break for new row
  // Add Distribution List Link field with get_query filter
  return fields;
}
```

#### Dynamic Filtering
```javascript
get_query: function() {
  return {
    filters: [
      ['Client Distribution List', 'reference_doctype', '=', doctype_filter]
    ]
  };
}
```

#### Auto-Fill Logic
```javascript
apply_distribution_list() {
  frappe.call({
    method: 'frappe.client.get',
    args: { doctype: 'Client Distribution List', name: selected_list },
    callback: (r) => {
      // Set recipients, cc, bcc, sender from distribution list record
    }
  });
}
```

### 3. avalonplus.bundle.js
**Path:** `apps/avalonplus/public/js/avalonplus.bundle.js`

**Change:**
```javascript
import './templates/document_intelligence_analysis.html';
import './email_distribution.js';  // Added line
```

**Reason:** Global loading ensures the monkey-patch applies to all CommunicationComposer instances

### 4. hooks.py
**Path:** `apps/avalonplus/hooks.py`

**Previous (Not Used):**
```python
doctype_js = {
    "Email": "public/js/email_distribution.js"
}
```

**Current (Correct):**
- Email field is NOT in doctype_js because Email uses a custom dialog, not a standard form
- Loaded globally via app_include_js (avalonplus.bundle.js)

## Database Schema

### Client Distribution List Table Structure
```sql
CREATE TABLE `tabClient Distribution List` (
  `name` VARCHAR(255) PRIMARY KEY,
  `client` VARCHAR(140),
  `reference_doctype` VARCHAR(140),  -- "Case" or "Intake"
  `from_account` VARCHAR(140),
  `from` VARCHAR(255),               -- fetch_from: from_account.email_id
  `to` LONGTEXT,
  `cc` LONGTEXT,                     -- Changed to TEXT (unlimited)
  `bcc` VARCHAR(255),
  `client_name` VARCHAR(255)         -- fetch_from: client.client_name
);
```

## Data Flow

### 1. Dialog Opening
```
User clicks "New Email" on Case/Intake
  ↓
Form calls compose_mail() method
  ↓
Creates new CommunicationComposer(doc: case_or_intake)
  ↓
Constructor stores reference_doctype = "Case" or "Intake"
```

### 2. Field Rendering
```
get_fields() called
  ↓
Original fields extracted
  ↓
Column Break added after sender (From field)
  ↓
Section Break added after recipients (To field)
  ↓
Distribution List Link field added with get_query
  ↓
Dialog rendered with new structure
```

### 3. List Filtering
```
User clicks Distribution List dropdown
  ↓
Field's get_query() executed with stored reference_doctype
  ↓
Frappe sends query: WHERE reference_doctype = "Case" (or "Intake")
  ↓
Only matching distribution lists displayed in dropdown
```

### 4. Auto-Fill
```
User selects distribution list
  ↓
onchange handler triggers apply_distribution_list()
  ↓
frappe.call() fetches full distribution list record
  ↓
dialog.set_value() updates each field:
   - recipients = dist.to
   - cc = dist.cc
   - bcc = dist.bcc
   - sender = dist.from
  ↓
Success notification shown
```

## Performance Considerations

- **Lazy Loading:** Distribution lists only fetched when selected
- **Caching:** Frappe's form caching applies to distribution list records
- **Query Optimization:** Single-field filtering on indexed reference_doctype field
- **Client-Side:** No server-side computation beyond Frappe's standard filtering

## Browser Compatibility

- Tested on: Chrome, Firefox, Edge (modern versions)
- Requires: ES6 class syntax support
- Frappe v14.x required for API consistency

## Security

- **Permissions:** Uses existing Client Distribution List permissions
- **Field Filtering:** Reference_doctype is server-side validated
- **User Context:** Auto-detects user's email accounts from boot settings

## Logging

Console logs (development):
```javascript
✓ CommunicationComposer initialized with doctype: Case
✓ get_query called - reference_doctype: Case
✓ Filtering distribution lists by: { reference_doctype: 'Case' }
✓ Email Distribution List extension loaded
```

## Known Limitations

1. **Reference DocType Required:** Distribution lists must have reference_doctype populated
2. **Email Accounts:** Requires at least one email account configured for the user
3. **Dialog Lifecycle:** Patch applies only when email dialog is created
4. **Case/Intake Only:** Currently hardcoded for Case and Intake (can be extended)

## Future Enhancements

1. Support for other doctypes (automatic via reference_doctype field)
2. Distribution list templates (pre-configured default email templates)
3. Batch operations (send to multiple distribution lists)
4. Distribution list scheduling
5. Auto-save distribution list selections per user preference
