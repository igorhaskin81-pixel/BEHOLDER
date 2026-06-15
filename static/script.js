function showResolution(){

    document.getElementById("resolution-text").innerHTML =
        screen.width + " x " + screen.height;

}

function showPCInfo(){

    const info =
        `
        OS: ${navigator.platform}<br>
        CPU Cores: ${navigator.hardwareConcurrency}<br>
        RAM: ${navigator.deviceMemory || "Unknown"} GB<br>
        Browser: ${navigator.userAgent}
        `;

    document.getElementById("pc-info").innerHTML = info;

}