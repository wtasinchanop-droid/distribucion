# Correo - Email Distribution System Migration

## 📋 Índice de Archivos

### 📖 Documentación
1. **README.md** - Descripción general y cambios realizados
2. **QUICK_REFERENCE.md** - Guía rápida de instalación y uso
3. **TECHNICAL_DETAILS.md** - Detalles técnicos de la arquitectura
4. **CHECKLIST.md** - Lista de verificación para testing y deployment
5. **INDEX.md** - Este archivo

### 🔧 Scripts
1. **install.sh** - Script automatizado de instalación
2. **email_distribution_migration.py** - Script de migración Python

---

## 🚀 Quick Start

### Para Instalar
```bash
cd /workspace/development/frappe-bench
bash ../migraciones/correo_migracion/install.sh
```

### Para Entender el Sistema
1. Lee primero: **QUICK_REFERENCE.md** (2 min)
2. Luego: **README.md** (5 min)
3. Si necesitas detalles: **TECHNICAL_DETAILS.md** (10 min)

### Para Testing
- Usa: **CHECKLIST.md** para seguimiento de pruebas

---

## 📝 Resumen de Cambios

| Aspecto | Cambio | Archivo |
|--------|--------|---------|
| **Base de Datos** | CC field: Data → Text | `client_distribution_list.json` |
| **Frontend** | Nuevo campo Distribution List | `email_distribution.js` (NEW) |
| **Bundle** | Incluir email_distribution.js | `avalonplus.bundle.js` |
| **Configuración** | Remover Email de doctype_js | `hooks.py` |

---

## ✨ Características

✅ **Auto-filtrado** por tipo de documento (Case/Intake)  
✅ **Auto-relleno** de To, CC, BCC, From con un clic  
✅ **Sin límite de caracteres** en el campo CC  
✅ **No afecta** otras funcionalidades de email  
✅ **Interfaz limpia** e intuitiva  

---

## 🔍 Estructura de Carpetas

```
correo_migracion/
├── INDEX.md                          ← Estás aquí
├── README.md                         ← Descripción técnica
├── QUICK_REFERENCE.md                ← Guía rápida
├── TECHNICAL_DETAILS.md              ← Arquitectura
├── CHECKLIST.md                      ← Testing
├── install.sh                        ← Script instalación
└── email_distribution_migration.py   ← Migración Python
```

---

## 📍 Localización de Cambios en el Código

### Archivos Modificados
```
apps/avalonplus/
├── avalonplus/
│   └── avalon_plus/doctype/
│       └── client_distribution_list/
│           └── client_distribution_list.json        [MODIFICADO]
├── public/js/
│   ├── email_distribution.js                       [NUEVO]
│   └── avalonplus.bundle.js                        [MODIFICADO]
└── hooks.py                                         [MODIFICADO]
```

### Cambios Específicos

**client_distribution_list.json** (línea ~47)
```json
// Antes
"fieldtype": "Data"

// Después
"fieldtype": "Text"
```

**avalonplus.bundle.js** (línea 2)
```javascript
// Agregado
import './email_distribution.js';
```

**hooks.py** (línea 40-43)
```python
# Antes
doctype_js = {
    "Case": "avalon_plus/doctype/case/sla_notifications_init.js",
    "Email": "public/js/email_distribution.js"
}

# Después
doctype_js = {
    "Case": "avalon_plus/doctype/case/sla_notifications_init.js"
}
```

---

## ⚡ Comandos Útiles

### Compilar cambios
```bash
bench build --app avalonplus
```

### Ejecutar migraciones
```bash
bench migrate
```

### Limpiar caché
```bash
bench clear-cache
```

### Ver logs
```bash
tail -f sites/logs/bench.log
```

### Usar script de instalación
```bash
bash install.sh
```

### Revertir cambios (rollback)
```bash
git checkout -- apps/avalonplus/
bench build --app avalonplus
bench migrate
bench clear-cache
```

---

## 🧪 Testing Básico

### En Case
1. Abre un documento Case
2. Click en "New Email"
3. Verifica que aparezca "Distribution List" campo
4. Selecciona una lista tipo "Case"
5. Verifica auto-llenado de campos

### En Intake
1. Abre un documento Intake
2. Click en "New Email"
3. Verifica que aparezca "Distribution List" campo
4. Selecciona una lista tipo "Intake"
5. Verifica auto-llenado de campos

---

## 🆘 Troubleshooting

### El campo Distribution List no aparece
- [ ] ¿Ejecutaste `bench build`?
- [ ] ¿Limpiaste caché del navegador (Ctrl+Shift+Delete)?
- [ ] ¿Refrescaste la página (Ctrl+F5)?
- [ ] ¿Checkeaste la consola (F12) para errores?

### El dropdown está vacío
- [ ] ¿Hay distribution lists creadas?
- [ ] ¿Tienen el `reference_doctype` lleno (Case/Intake)?
- [ ] ¿Abriste el email desde un Case o Intake?

### Los campos no se rellenan
- [ ] ¿La distribution list tiene valores en To/CC/BCC/From?
- [ ] ¿Chequea la consola del navegador para errores de API?

---

## 📞 Support

### Preguntas Frecuentes

**P: ¿Afecta otras funcionalidades de email?**  
R: No, solo agrega un campo nuevo. Email funciona igual que antes.

**P: ¿Puedo enviar sin seleccionar distribution list?**  
R: Sí, el campo es opcional. Puedes ignorarlo y rellenar manualmente.

**P: ¿Se guardan las listas que selecciono?**  
R: No, es solo para esa sesión. Diseño intencional.

**P: ¿Funciona en móvil?**  
R: Sí, es totalmente responsive.

**P: ¿Qué pasa si hay errors en la consola?**  
R: Revisa que `reference_doctype` esté correcto en las listas.

---

## 📌 Versión y Metadata

- **Versión:** 1.0
- **Fecha:** January 2026
- **Framework:** Frappe v14.x
- **Aplicación:** Avalonplus
- **Estado:** Production Ready ✅
- **Tipo Cambio:** Feature Addition (Non-Breaking)

---

## 📚 Referencias

- Frappe Framework: https://docs.frappe.io
- Client Distribution List DocType: Ver en apps/avalonplus
- CommunicationComposer: Ver en frappe/public/js/frappe/views/communication.js

---

**Última actualización:** January 28, 2026  
**Autor:** Automated Migration System  
**Status:** Ready for Deployment ✅
