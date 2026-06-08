document.addEventListener("change", function(e){

    if(e.target.classList.contains("medicine-select")){

        fetch(
            `/ajax/get-rate/?type=MEDICINE&id=${e.target.value}`
        )
        .then(response => response.json())
        .then(data => {

            let row = e.target.closest("tr");

            row.querySelector(".rate").value =
                data.rate;

            calculateAmount(row);

        });
    }

});