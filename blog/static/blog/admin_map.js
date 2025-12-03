document.addEventListener("DOMContentLoaded", function () {
    const latInput = document.querySelector("#id_latitude");
    const lngInput = document.querySelector("#id_longitude");

    if (!latInput || !lngInput) return;

    // Trova la "riga" del campo longitude (form-row del Django admin)
    const lngRow = lngInput.closest(".form-row") || lngInput.parentElement;

    // Crea una nuova riga per la mappa e la posiziono SOTTO latitude/longitude
    const mapRow = document.createElement("div");
    mapRow.className = "form-row field-map";

    const mapDiv = document.createElement("div");
    mapDiv.id = "admin-map";
    mapDiv.style.width = "100%";
    mapDiv.style.height = "350px";
    mapDiv.style.marginTop = "10px";

    mapRow.appendChild(mapDiv);

    // Inserisco la mappa subito DOPO la riga del campo longitude
    if (lngRow && lngRow.parentNode) {
        lngRow.parentNode.insertBefore(mapRow, lngRow.nextSibling);
    } else {
        // fallback: se qualcosa va storto, la metto dopo il campo longitude
        lngInput.parentElement.appendChild(mapDiv);
    }

    // Inizializzo la mappa Leaflet
    const map = L.map("admin-map").setView([20, 0], 2);

    L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
        maxZoom: 19,
    }).addTo(map);

    let marker = null;

    // Se ci sono già valori, mostra il marker
    if (latInput.value && lngInput.value) {
        const lat = parseFloat(latInput.value);
        const lng = parseFloat(lngInput.value);
        if (!isNaN(lat) && !isNaN(lng)) {
            marker = L.marker([lat, lng]).addTo(map);
            map.setView([lat, lng], 6);
        }
    }

    // Clic sulla mappa → aggiorna coordinate + marker
    map.on("click", function (e) {
        const { lat, lng } = e.latlng;
        latInput.value = lat.toFixed(6);
        lngInput.value = lng.toFixed(6);

        if (marker) {
            map.removeLayer(marker);
        }
        marker = L.marker([lat, lng]).addTo(map);
    });
});
