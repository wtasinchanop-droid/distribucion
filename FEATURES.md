# 📧 Email Distribution System - What's New

## Visión General

Se ha implementado un **sistema inteligente de listas de distribución** para envío de correos desde documentos Case e Intake. El sistema detecta automáticamente el tipo de documento y muestra solo las listas relevantes.

---

## Antes vs Después

### ANTES ❌
```
Usuario abre email desde Case
    ↓
Ingresa manualmente: To, CC, BCC, From
    ↓
Corre riesgo de error
    ↓
Sin forma de guardar/reutilizar combinaciones
```

### DESPUÉS ✅
```
Usuario abre email desde Case
    ↓
Selecciona "Distribution List" del dropdown
    ↓
Todos los campos se rellenan automáticamente
    ↓
Rápido, sin errores, reutilizable
```

---

## Interfaz del Usuario

### El Nuevo Campo

```
┌─────────────────────────────────────────────────────┐
│ Case: AVA-2023-0413                                 │
├─────────────────────────────────────────────────────┤
│                                                     │
│ From *                      To                       │
│ [am@avalonplus.com]    [wtasinchano@gmail.com]      │
│                                                     │
│ Distribution List                                   │
│ [Select a list to auto-fill recipients] [∨]         │
│                                                     │
│ Subject *                                           │
│ [Case: AVA-2023-0413                          ]     │
│                                                     │
│ Message                                             │
│ ╔═════════════════════════════════════════════════╗ │
│ ║                                                 ║ │
│ ║         [Compose your email here...]            ║ │
│ ║                                                 ║ │
│ ╚═════════════════════════════════════════════════╝ │
│                                    [Discard] [Send] │
└─────────────────────────────────────────────────────┘
```

### Al Hacer Click en Distribution List

```
┌──────────────────────────────────────────────┐
│ Distribution List            [∨]              │
├──────────────────────────────────────────────┤
│ ▶ AXA SEGUROS, S.A. - Case                   │
│ ▶ MetLife Mexico, S.A. - Case                │
│ ▶ Prueba - Case                              │
│                                              │
│ (Nota: Solo Case lists aparecen porque)      │
│ (abriste el email desde un Case document)    │
└──────────────────────────────────────────────┘
```

### Después de Seleccionar

```
┌─────────────────────────────────────────────────────┐
│ From *                      To                       │
│ [am@avalonplus.com]    [contact1@company.com]       │
│                        [contact2@company.com]       │
│                                                     │
│ Distribution List                                   │
│ [AXA SEGUROS, S.A. - Case]         [∨]             │
│                                                     │
│ ✓ Distribution list applied        [green check]   │
│                                                     │
│ Subject *                                           │
│ [Case: AVA-2023-0413                          ]     │
│                                                     │
│ Message                                             │
│ ╔═════════════════════════════════════════════════╗ │
│ ║                                                 ║ │
│ ║    (Auto-llenado con From, To, CC, BCC)         ║ │
│ ║                                                 ║ │
│ ╚═════════════════════════════════════════════════╝ │
│                                    [Discard] [Send] │
└─────────────────────────────────────────────────────┘
```

---

## Cambios Técnicos

### 1️⃣ Base de Datos
**Problema:** Campo CC tenía límite de 150 caracteres  
**Solución:** Cambiar de tipo "Data" a "Text"  
**Archivo:** `client_distribution_list.json`

```json
ANTES:  "fieldtype": "Data"
DESPUÉS: "fieldtype": "Text"
```

### 2️⃣ Código JavaScript
**Problema:** No había forma de seleccionar distribution lists en email  
**Solución:** Crear módulo que extienda CommunicationComposer  
**Archivo:** `email_distribution.js` (NUEVO)

```javascript
✨ Características:
- Extiende clase CommunicationComposer de Frappe
- Añade campo Link a Client Distribution List
- Filtra automáticamente por tipo de documento
- Auto-llena To, CC, BCC, From al seleccionar
- Alinea campos correctamente en el formulario
```

### 3️⃣ Bundle de Aplicación
**Problema:** El script no se cargaba globalmente  
**Solución:** Incluir en el bundle de la aplicación  
**Archivo:** `avalonplus.bundle.js`

```javascript
AGREGADO: import './email_distribution.js';
```

### 4️⃣ Configuración
**Problema:** Email usa diálogo custom, no form estándar  
**Solución:** Cargar globalmente, no via doctype_js  
**Archivo:** `hooks.py`

```python
REMOVIDO: "Email": "public/js/email_distribution.js"
RAZÓN: Cargado via bundle (global) en lugar de doctype_js
```

---

## Flujo de Datos

```
┌─────────────────────────────────────────────────────┐
│ 1. Usuario hace click "New Email"                   │
├─────────────────────────────────────────────────────┤
│ ↓ Email Dialog se abre                               │
│ ↓ Monkey-patch agrega Distribution List field        │
│ ↓ Campo muestra valores filtrados por doctype        │
├─────────────────────────────────────────────────────┤
│ 2. Usuario selecciona una distribution list          │
├─────────────────────────────────────────────────────┤
│ ↓ frappe.call() obtiene el registro completo         │
│ ↓ dialog.set_value() rellena cada campo              │
│ ↓ Notificación de éxito aparece                      │
├─────────────────────────────────────────────────────┤
│ 3. Usuario completa mensaje y hace click "Send"      │
├─────────────────────────────────────────────────────┤
│ ↓ Email se envía a todos los destinatarios           │
│ ↓ Comunicación se registra en el documento           │
└─────────────────────────────────────────────────────┘
```

---

## Beneficios

| Beneficio | Descripción |
|-----------|-------------|
| ⚡ **Rapidez** | Selecciona distribución list → campos auto-rellenados |
| 🎯 **Precisión** | No hay errores de tipeo en emails |
| 📚 **Reutilizable** | Guarda combinaciones de emails como distribution lists |
| 🔒 **Seguro** | Usa permisos de Frappe existentes |
| 🎨 **Intuitivo** | Interfaz limpia y fácil de usar |
| ♻️ **No invasivo** | Otros emails funcionan igual que antes |

---

## Compatibilidad

✅ Case documents  
✅ Intake documents  
✅ Múltiples email accounts  
✅ Chrome, Firefox, Edge (v14.x+)  
✅ Desktop y mobile (responsive)  
✅ Frappe v14.x  

---

## Ejemplo de Uso Real

### Escenario
Tienes 3 clientes, cada uno con múltiples contactos que cambian frecuentemente.

### Problema Anterior
```
Para cada email debía:
1. Buscar emails de contactos del cliente
2. Copiar y pegar manualmente
3. Riesgo de olvidar alguien o equivocar un email
4. Si los emails cambian, repetir todo de nuevo
```

### Solución Actual
```
1. Creas 3 distribution lists (una por cliente)
2. Cada lista contiene todos los contactos del cliente
3. Para enviar email: selecciona la lista → ¡listo!
4. Si emails cambian: actualiza la distribution list (una sola vez)
```

---

## Instalación Rápida

```bash
# Opción 1: Script automático
cd /workspace/development/frappe-bench
bash ../migraciones/correo_migracion/install.sh

# Opción 2: Manual
cd /workspace/development/frappe-bench
bench build --app avalonplus
bench migrate
bench clear-cache
```

---

## Testing Básico

```bash
1. Abre browser: http://avalonplus.local
2. Abre un Case o Intake
3. Click "New Email"
4. Verifica que aparezca "Distribution List" campo
5. Click dropdown → ¡debería mostrar listas!
6. Selecciona una → campos se rellenan automáticamente
7. Click "Send" → ¡funciona!
```

---

## Preguntas Frecuentes

**P: ¿Debo usar una distribution list?**  
R: No, es completamente opcional. Puedes rellenar emails manualmente igual.

**P: ¿Qué pasa si no hay listas disponibles?**  
R: El campo estará vacío, pero puedes seguir escribiendo emails normalmente.

**P: ¿Se pueden crear nuevas distribution lists?**  
R: Sí, accede a "Client Distribution List" desde el menú principal.

**P: ¿Funciona para otros documentos?**  
R: Por ahora solo Case e Intake. Se puede extender a otros en el futuro.

**P: ¿Los emails se envían diferente?**  
R: No, todo el envío es igual. Solo la selección de destinatarios es más fácil.

---

## Próximos Pasos

1. ✅ Lee: `QUICK_REFERENCE.md`
2. ✅ Ejecuta: `install.sh`
3. ✅ Prueba: Abre Case/Intake → New Email
4. ✅ Usa: Distribution List field

---

**Version:** 1.0  
**Status:** ✅ Production Ready  
**Fecha:** January 2026
