inputName = document.getElementById('idName');

$('idName').on('input', function(){
    console.log('Значение изменилось на:', $(this).val());
    // console.log(hidden_crsf);
})