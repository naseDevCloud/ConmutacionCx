
document.addEventListener('DOMContentLoaded', () => {
    const cargarBtn = document.getElementById('cargar-datos');
    const resumenBtn = document.getElementById('mostrar-resumen');
    const tablaBody = document.querySelector('#centrales-table tbody');
    const resumenBody = document.querySelector('#resumen-table tbody');
    const totalVozEl = document.getElementById('total-voz');
    const totalAbaEl = document.getElementById('total-aba');
    const tablaContainer = document.getElementById('tabla-container');

    let nodosData = []; // Almacena los datos originales
    const afectaciones = new Map(); // Guarda las centrales afectadas

    // 1. Cargar datos desde Django
    cargarBtn.addEventListener('click', async () => {
        try {
            const response = await fetch('/json-nodos-impacto/');
            
            if (!response.ok) {
                throw new Error(`Error HTTP: ${response.status}`);
            }
            
            nodosData = await response.json();
            renderTabla(nodosData);
            tablaContainer.style.display = 'block';
            resumenBtn.disabled = false;
            
        } catch (error) {
            console.error('Error al cargar datos:', error);
            alert('No se pudieron cargar las centrales. Ver consola para detalles.');
        }
    });

    // 2. Renderizar tabla con datos
    function renderTabla(data) {
        tablaBody.innerHTML = data.map(nodo => `
            <tr data-id="${nodo.id}">
                <td><input type="checkbox" class="select-nodo"></td>
                <td>${nodo.codigo_contable}</td>
                <td>${nodo.central}</td>
                <td>${nodo.modelo}</td>
                <td>${nodo.serial}</td>
                <td>${nodo.voz}</td>
                <td>${nodo.aba}</td>
                <td>
                    <select class="form-select afectacion-select">
                        <option value="0">Ninguna</option>
                        <option value="1">Solo Voz</option>
                        <option value="2">Solo ABA</option>
                        <option value="3">Ambos</option>
                    </select>
                </td>
            </tr>
        `).join('');
    }

    // 3. Generar resumen de afectación
    resumenBtn.addEventListener('click', () => {
        const filas = document.querySelectorAll('#centrales-table tbody tr');
        let totalVoz = 0, totalAba = 0;
        
        resumenBody.innerHTML = '';
        afectaciones.clear();

        filas.forEach(fila => {
            const id = fila.dataset.id;
            const seleccionado = fila.querySelector('.select-nodo').checked;
            const afectacion = parseInt(fila.querySelector('.afectacion-select').value);
            
            if (seleccionado && afectacion > 0) {
                const nodo = nodosData.find(n => n.id == id);
                const vozAfectada = (afectacion === 1 || afectacion === 3) ? nodo.voz : 0;
                const abaAfectada = (afectacion === 2 || afectacion === 3) ? nodo.aba : 0;
                
                afectaciones.set(id, { ...nodo, vozAfectada, abaAfectada });
                totalVoz += vozAfectada;
                totalAba += abaAfectada;
            }
        });

        // Llenar tabla resumen
        afectaciones.forEach(nodo => {
            resumenBody.innerHTML += `
                <tr>
                    <td>${nodo.codigo_contable}</td>
                    <td>${nodo.central}</td>
                    <td>${nodo.modelo}</td>
                    <td>${nodo.serial}</td>
                    <td class="${nodo.vozAfectada ? 'servicio-afectado' : ''}">${nodo.vozAfectada || '-'}</td>
                    <td class="${nodo.abaAfectada ? 'servicio-afectado' : ''}">${nodo.abaAfectada || '-'}</td>
                </tr>
            `;
        });

        // Actualizar totales
        totalVozEl.textContent = `Servicios de Voz afectados: ${totalVoz}`;
        totalAbaEl.textContent = `Servicios de ABA afectados: ${totalAba}`;
        
        
    });
});
