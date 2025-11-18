/**
 * Validación de Formulario de Registro - Ejercicio 3.1
 * Implementa validación en tiempo real para todos los campos del formulario.
 */

// Referencias a elementos del formulario
const form = document.getElementById('registroForm');
const nombreInput = document.getElementById('nombre');
const emailInput = document.getElementById('email');
const passwordInput = document.getElementById('password');
const confirmPasswordInput = document.getElementById('confirmPassword');
const fechaNacimientoInput = document.getElementById('fechaNacimiento');
const telefonoInput = document.getElementById('telefono');

// Estado de validación
const validationState = {
    nombre: false,
    email: false,
    password: false,
    confirmPassword: false,
    fechaNacimiento: false,
    telefono: true // Opcional, por defecto válido
};

/**
 * Muestra un mensaje de error en un campo.
 * @param {string} fieldId - ID del campo
 * @param {string} message - Mensaje de error
 */
function showError(fieldId, message) {
    const errorElement = document.getElementById(`${fieldId}-error`);
    const inputElement = document.getElementById(fieldId);
    
    if (errorElement) {
        errorElement.textContent = message;
        errorElement.className = 'error';
    }
    
    if (inputElement) {
        inputElement.classList.remove('valid');
        inputElement.classList.add('invalid');
    }
}

/**
 * Muestra un mensaje de éxito en un campo.
 * @param {string} fieldId - ID del campo
 */
function showSuccess(fieldId) {
    const errorElement = document.getElementById(`${fieldId}-error`);
    const inputElement = document.getElementById(fieldId);
    
    if (errorElement) {
        errorElement.textContent = '';
        errorElement.className = '';
    }
    
    if (inputElement) {
        inputElement.classList.remove('invalid');
        inputElement.classList.add('valid');
    }
}

/**
 * Valida que el nombre contenga solo letras y espacios.
 * @param {string} nombre - Nombre a validar
 * @returns {boolean} - True si es válido
 */
function validateNombre(nombre) {
    if (!nombre || nombre.trim().length === 0) {
        showError('nombre', 'El nombre es obligatorio');
        return false;
    }
    
    const nombreRegex = /^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]+$/;
    if (!nombreRegex.test(nombre.trim())) {
        showError('nombre', 'El nombre solo puede contener letras y espacios');
        return false;
    }
    
    if (nombre.trim().length < 2) {
        showError('nombre', 'El nombre debe tener al menos 2 caracteres');
        return false;
    }
    
    showSuccess('nombre');
    return true;
}

/**
 * Valida el formato de email.
 * @param {string} email - Email a validar
 * @returns {boolean} - True si es válido
 */
function validateEmail(email) {
    if (!email || email.trim().length === 0) {
        showError('email', 'El email es obligatorio');
        return false;
    }
    
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!emailRegex.test(email.trim())) {
        showError('email', 'Por favor ingrese un email válido');
        return false;
    }
    
    showSuccess('email');
    return true;
}

/**
 * Valida la contraseña según los requisitos:
 * - Mínimo 8 caracteres
 * - Al menos una mayúscula
 * - Al menos una minúscula
 * - Al menos un número
 * @param {string} password - Contraseña a validar
 * @returns {boolean} - True si es válida
 */
function validatePassword(password) {
    if (!password || password.length === 0) {
        showError('password', 'La contraseña es obligatoria');
        return false;
    }
    
    if (password.length < 8) {
        showError('password', 'La contraseña debe tener al menos 8 caracteres');
        return false;
    }
    
    if (!/[A-Z]/.test(password)) {
        showError('password', 'La contraseña debe contener al menos una letra mayúscula');
        return false;
    }
    
    if (!/[a-z]/.test(password)) {
        showError('password', 'La contraseña debe contener al menos una letra minúscula');
        return false;
    }
    
    if (!/[0-9]/.test(password)) {
        showError('password', 'La contraseña debe contener al menos un número');
        return false;
    }
    
    showSuccess('password');
    return true;
}

/**
 * Valida que la confirmación de contraseña coincida con la contraseña.
 * @param {string} confirmPassword - Confirmación de contraseña
 * @param {string} password - Contraseña original
 * @returns {boolean} - True si coincide
 */
function validateConfirmPassword(confirmPassword, password) {
    if (!confirmPassword || confirmPassword.length === 0) {
        showError('confirmPassword', 'Por favor confirme su contraseña');
        return false;
    }
    
    if (confirmPassword !== password) {
        showError('confirmPassword', 'Las contraseñas no coinciden');
        return false;
    }
    
    showSuccess('confirmPassword');
    return true;
}

/**
 * Valida la fecha de nacimiento y verifica que el usuario sea mayor de 18 años.
 * @param {string} fechaNacimiento - Fecha de nacimiento en formato YYYY-MM-DD
 * @returns {boolean} - True si es válida
 */
function validateFechaNacimiento(fechaNacimiento) {
    if (!fechaNacimiento || fechaNacimiento.trim().length === 0) {
        showError('fechaNacimiento', 'La fecha de nacimiento es obligatoria');
        return false;
    }
    
    const fecha = new Date(fechaNacimiento);
    const hoy = new Date();
    const edad = hoy.getFullYear() - fecha.getFullYear();
    const mes = hoy.getMonth() - fecha.getMonth();
    
    let edadReal = edad;
    if (mes < 0 || (mes === 0 && hoy.getDate() < fecha.getDate())) {
        edadReal = edad - 1;
    }
    
    if (edadReal < 18) {
        showError('fechaNacimiento', 'Debe ser mayor de 18 años para registrarse');
        return false;
    }
    
    if (fecha > hoy) {
        showError('fechaNacimiento', 'La fecha de nacimiento no puede ser futura');
        return false;
    }
    
    showSuccess('fechaNacimiento');
    return true;
}

/**
 * Valida el formato de teléfono (opcional).
 * Acepta formatos: (123) 456-7890, 123-456-7890, 1234567890, +1 123 456 7890
 * @param {string} telefono - Teléfono a validar
 * @returns {boolean} - True si es válido o está vacío
 */
function validateTelefono(telefono) {
    // Si está vacío, es válido (campo opcional)
    if (!telefono || telefono.trim().length === 0) {
        showSuccess('telefono');
        return true;
    }
    
    // Eliminar espacios, guiones, paréntesis y el signo +
    const telefonoLimpio = telefono.replace(/[\s\-\(\)\+]/g, '');
    
    // Validar que contenga solo dígitos y tenga entre 10 y 15 dígitos
    const telefonoRegex = /^\d{10,15}$/;
    if (!telefonoRegex.test(telefonoLimpio)) {
        showError('telefono', 'Por favor ingrese un número de teléfono válido (10-15 dígitos)');
        return false;
    }
    
    showSuccess('telefono');
    return true;
}

/**
 * Valida todos los campos del formulario.
 * @returns {boolean} - True si todos los campos son válidos
 */
function validateForm() {
    const nombreValido = validateNombre(nombreInput.value);
    const emailValido = validateEmail(emailInput.value);
    const passwordValido = validatePassword(passwordInput.value);
    const confirmPasswordValido = validateConfirmPassword(
        confirmPasswordInput.value, 
        passwordInput.value
    );
    const fechaNacimientoValida = validateFechaNacimiento(fechaNacimientoInput.value);
    const telefonoValido = validateTelefono(telefonoInput.value);
    
    validationState.nombre = nombreValido;
    validationState.email = emailValido;
    validationState.password = passwordValido;
    validationState.confirmPassword = confirmPasswordValido;
    validationState.fechaNacimiento = fechaNacimientoValida;
    validationState.telefono = telefonoValido;
    
    return nombreValido && emailValido && passwordValido && 
           confirmPasswordValido && fechaNacimientoValida && telefonoValido;
}

// Event listeners para validación en tiempo real
nombreInput.addEventListener('blur', function() {
    validationState.nombre = validateNombre(this.value);
});

nombreInput.addEventListener('input', function() {
    if (this.classList.contains('invalid')) {
        validateNombre(this.value);
    }
});

emailInput.addEventListener('blur', function() {
    validationState.email = validateEmail(this.value);
});

emailInput.addEventListener('input', function() {
    if (this.classList.contains('invalid')) {
        validateEmail(this.value);
    }
});

passwordInput.addEventListener('blur', function() {
    validationState.password = validatePassword(this.value);
    // Revalidar confirmación si ya tiene valor
    if (confirmPasswordInput.value) {
        validationState.confirmPassword = validateConfirmPassword(
            confirmPasswordInput.value, 
            this.value
        );
    }
});

passwordInput.addEventListener('input', function() {
    if (this.classList.contains('invalid')) {
        validatePassword(this.value);
    }
    // Revalidar confirmación en tiempo real
    if (confirmPasswordInput.value) {
        validateConfirmPassword(confirmPasswordInput.value, this.value);
    }
});

confirmPasswordInput.addEventListener('blur', function() {
    validationState.confirmPassword = validateConfirmPassword(
        this.value, 
        passwordInput.value
    );
});

confirmPasswordInput.addEventListener('input', function() {
    if (this.classList.contains('invalid')) {
        validateConfirmPassword(this.value, passwordInput.value);
    }
});

fechaNacimientoInput.addEventListener('blur', function() {
    validationState.fechaNacimiento = validateFechaNacimiento(this.value);
});

fechaNacimientoInput.addEventListener('change', function() {
    if (this.classList.contains('invalid')) {
        validateFechaNacimiento(this.value);
    }
});

telefonoInput.addEventListener('blur', function() {
    validationState.telefono = validateTelefono(this.value);
});

telefonoInput.addEventListener('input', function() {
    if (this.classList.contains('invalid')) {
        validateTelefono(this.value);
    }
});

// Manejo del envío del formulario
form.addEventListener('submit', function(event) {
    event.preventDefault();
    event.stopPropagation();
    
    if (validateForm()) {
        // Si todos los campos son válidos, mostrar mensaje de éxito
        alert('¡Registro exitoso! El formulario ha sido validado correctamente.');
        console.log('Datos del formulario:', {
            nombre: nombreInput.value,
            email: emailInput.value,
            fechaNacimiento: fechaNacimientoInput.value,
            telefono: telefonoInput.value || 'No proporcionado'
        });
        // Aquí se podría enviar el formulario al servidor
        // form.submit();
    } else {
        // Enfocar el primer campo con error
        const firstInvalidField = form.querySelector('.invalid');
        if (firstInvalidField) {
            firstInvalidField.focus();
        }
        alert('Por favor corrija los errores en el formulario antes de enviar.');
    }
});

