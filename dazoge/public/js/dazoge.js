function pic() {
    var bgm = [
        '/assets/dazoge/images/01.jpg',
        '/assets/dazoge/images/01.jpg', 
        '/assets/dazoge/images/01.jpg', 
        '/assets/dazoge/images/01.jpg', 
        '/assets/dazoge/images/01.jpg'
        ];
 
    $('.header-bg').css({
        'background' : 'url('+ bgm[Math.floor(Math.random() * bgm.length)] + ')',
        'background-repeat' : 'no-repeat',
        'background-position' : 'center',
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