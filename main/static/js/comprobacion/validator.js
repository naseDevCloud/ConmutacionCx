
listarCentrales = async()=> {const response = await fetch("/json-centrales/");
    const data = await response.json();
    return data.centrales;}

cargaInicial = async()=>{
    const centrales = await listarCentrales();
    const region = document.getElementById('region')
    const contenido = document.querySelector('.contenido__tabla')

    centrales.forEach(element => {
        let htmlcode = ``
        if(element.operatividad == true){
            htmlcode += `
                <tr>
                
                <td>${element.nombre}</td>
                <td>${element.tecnologia}</td>
                <td>${element.region}</td>
                <td>${element.contestadora}</td>
                <td>${element.serial}</td>
                <td class="central-ope" style="background-color: #5fb479;">
                    OPERATIVO
                </td>         
                </tr>
                `;
        }else if(element.operatividad == false){
            htmlcode += `
                <tr>
                
                <td>${element.nombre}</td>
                <td>${element.tecnologia}</td>
                <td>${element.region}</td>
                <td>${element.contestadora}</td>
                <td>${element.serial}</td>
                <td class="central-ope" style="background-color: #b45f65;">
                    FUERA DE SERVICIO
                </td>         
                </tr>
            `;
        };
        

 
        
        contenido.innerHTML+=htmlcode;

        

        


    });

    

};
document.addEventListener('DOMContentLoaded',()=>{
    cargaInicial();
    setTimeout(()=>{
    location.reload()
    }, 60000)

});