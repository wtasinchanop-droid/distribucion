# Migración: Sistema de Distribución de Correos

## Descripción
Implementación del sistema de listas de distribución para envío automático de correos desde Case e Intake con auto-llenado de campos To, CC, BCC y From.

## Cambios Realizados

### 1. Modificación del DocType: Client Distribution List
**Archivo:** `/workspace/development/frappe-bench/apps/avalonplus/avalonplus/avalon_plus/doctype/client_distribution_list/client_distribution_list.json`

**Cambio:** Campo CC cambió de tipo "Data" a "Text"
- **Razón:** Remover el límite de 150 caracteres que impone el tipo "Data"
- **Impacto:** Permite agregar más direcciones de correo en el campo CC

### 2. Creación de JavaScript para Monkey-Patch del CommunicationComposer
**Archivo:** `/workspace/development/frappe-bench/apps/avalonplus/avalonplus/public/js/email_distribution.js`

**Funcionalidad:**
- Extiende la clase `frappe.views.CommunicationComposer`
- Agrega un campo "Distribution List" al diálogo de composición de correos
- Filtra las listas de distribución según el tipo de documento (Case o Intake)
- Al seleccionar una lista, auto-llena: To, CC, BCC y From
- Alinea correctamente los campos From y To en la misma fila

**Características:**
- Field posicionado debajo del campo "To" en su propia fila
- Filtrado automático por `reference_doctype`
- Mensaje de confirmación al aplicar la distribución

### 3. Modificación del Bundle JavaScript
**Archivo:** `/workspace/development/frappe-bench/apps/avalonplus/avalonplus/public/js/avalonplus.bundle.js`

**Cambio:** Se agregó import del módulo email_distribution
```javascript
import './email_distribution.js';
```

**Razón:** Asegurar que el script se cargue globalmente en todas las páginas

### 4. Modificación del Archivo hooks.py
**Archivo:** `/workspace/development/frappe-bench/apps/avalonplus/avalonplus/hooks.py`

**Cambio:** Se removió el hook `doctype_js` para Email
- De: `"Email": "public/js/email_distribution.js"`
- A: Se maneja via bundle.js

**Razón:** El email usa un diálogo custom que no es un Form estándar, por lo que se debe cargar globalmente

## Instalación/Aplicación de la Migración

```bash
cd /workspace/development/frappe-bench

# 1. Compilar los cambios de JavaScript
bench build --app avalonplus

# 2. Ejecutar migración (si aplica)
bench migrate

# 3. Limpiar caché
bench clear-cache
```

## Testing

1. Abrir un documento Case o Intake
2. Hacer clic en "New Email" en la sección de comunicaciones
3. Verificar que aparezca el campo "Distribution List" debajo de "To"
4. Seleccionar una lista de distribución
5. Verificar que se llenen automáticamente To, CC, BCC y From
6. Verificar que las listas mostradas correspondan al tipo de documento (Case o Intake)

## Dependencias
- Frappe Framework v14.x
- Avalonplus custom app
- DocType: Client Distribution List (debe existir con campos: to, cc, bcc, from, reference_doctype)

## Notas
- Los cambios en el CC field (Data → Text) permiten dirección de correos más largas
- El filtrado por reference_doctype requiere que las listas de distribución tengan el campo lleno correctamente
- El sistema auto-detecta Case o Intake y filtra las listas disponibles automáticamente
