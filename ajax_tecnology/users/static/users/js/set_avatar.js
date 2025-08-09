function setAvatar(avatarTitle, avatarCounter) {
    avatars = document.querySelectorAll('.image-button')
    currentButton = avatars[avatarCounter - 1];
    
    if (!currentButton.classList.contains('active-img-button')) {
        currentButton.classList.add('active-img-button');
        for(let img = 0; img < avatars.length; img++) {
            if (img != avatarCounter - 1) {
                avatars[img].classList.remove('active-img-button');
            }
        }
    }

    let select = document.getElementById('id_avatar');
    select.value = avatarTitle;
}