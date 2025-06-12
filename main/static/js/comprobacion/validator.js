
listarCentrales = async()=> {const response = await fetch("/json-centrales/");
    const data = await response.json();
    return data.centrales;}


const cargaInicial = async()=> {
    const centrales = await listarCentrales();
    const regionSelect = document.getElementById('region');
    const contenido = document.querySelector('.contenido__tabla');

    const renderizarCentrales = (filtradas) => {
        contenido.innerHTML = filtradas.map(element => {
            const estado = element.operatividad 
                ? ['OPERATIVO', '#5fb479'] 
                : ['FUERA DE SERVICIO', '#b45f65'];
            
            return `
                <tr>
                    <td>${element.nombre}</td>
                    <td>${element.tecnologia}</td>
                    <td>${element.region}</td>
                    <td>${element.contestadora}</td>
                    <td>${element.serial}</td>
                    <td class="central-ope" style="background-color: ${estado[1]}">
                        ${estado[0]}
                    </td>         
                </tr>
            `;
        }).join('');
    };

    // Carga inicial
    renderizarCentrales(centrales.filter(a => a.region === "CAPITAL"));

    // Event listener para cambios en el select
    regionSelect.addEventListener("change", (e) => {
        const region = e.target.value;
        if (region) {
            renderizarCentrales(centrales.filter(a => a.region === region));
        }
    });
};
    
document.addEventListener('DOMContentLoaded',()=>{
    cargaInicial();
    setTimeout(()=>{
    location.reload()
    }, 60000)

});