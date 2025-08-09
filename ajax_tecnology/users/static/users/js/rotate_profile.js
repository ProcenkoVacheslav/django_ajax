const data_name_list = [
    'Никнэйм',
    'Имя',
    'Фамилия',
    'Почта',
]

const datas_list = [];

const datas_text = document.querySelectorAll('.data li p');
const data_block = document.querySelector('.datas');

for (data of datas_text) {
    datas_list.push(data.textContent);
}

window.addEventListener('resize', function() {

    var datas_name = document.querySelector('.datas-name');
    var datas = document.querySelector('.data');

    if (window.innerWidth < 1030) {
        if (document.querySelectorAll(".data").length) {
            datas.remove();
            datas_name.remove();

            data_block.innerHTML = '<ul><li class="data-name"><p>Никнэйм</p></li><li class="data-data"><p>' + datas_list[0] + '</p></li><li class="data-name"><p>Имя</p></li><li class="data-data"><p>' + datas_list[1] + '</p></li><li class="data-name"><p>Фамилия</p></li><li class="data-data"><p>' + datas_list[2] + '</p></li><li class="data-name"><p>Почта</p></li><li class="data-data"><p>' + datas_list[3] + '</p></li></ul>'
        }
    }

    if (window.innerWidth >= 1030) {
        if (document.querySelectorAll(".data").length == 0) {
            data_block.innerHTML = '<ul class="datas-name"><li><p>Никнэйм</p></li><li><p>Имя</p></li><li><p>Фамилия</p></li><li><p>Почта</p></li></ul>' + '<ul class="data"><li><p>' + datas_list[0] + '</p></li><li><p>' + datas_list[1] + '</p></li><li><p>' + datas_list[2] + '</p></li><li><p>' + datas_list[3] + '</p></li></ul>'
        }
    }
});

if (window.innerWidth < 1030) {
    if (document.querySelectorAll(".data").length) {

        var datas_name = document.querySelector('.datas-name');
        var datas = document.querySelector('.data');

        datas.remove();
        datas_name.remove();

        data_block.innerHTML = '<ul><li class="data-name"><p>Никнэйм</p></li><li class="data-data"><p>' + datas_list[0] + '</p></li><li class="data-name"><p>Имя</p></li><li class="data-data"><p>' + datas_list[1] + '</p></li><li class="data-name"><p>Фамилия</p></li><li class="data-data"><p>' + datas_list[2] + '</p></li><li class="data-name"><p>Почта</p></li><li class="data-data"><p>' + datas_list[3] + '</p></li></ul>'
    }
}