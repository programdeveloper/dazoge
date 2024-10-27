function pic() {
    var bgm = [
        '/assets/dazoge/images/01.jpg',
        '/assets/dazoge/images/02.jpg', 
        '/assets/dazoge/images/03.jpg', 
        '/assets/dazoge/images/04.jpg', 
        '/assets/dazoge/images/05.jpg'
        ];
 
    $('.header-bg').css({
        'background' : 'url('+ bgm[Math.floor(Math.random() * bgm.length)] + ')',
        'background-repeat' : 'no-repeat',
        'background-position' : 'bottom',
        'background-size' : 'cover' 
    });
}
pic();

if(window.location.hash) {
      var hash = window.location.hash.substring(1);
      $(document.body).animate({
          'scrollTop':   $('#' + hash).offset().top
      }, 2000);
}