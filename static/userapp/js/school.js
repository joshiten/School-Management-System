window.addEventListener('load', function () {
    setTimeout(function () {
        document.getElementById('spinner').classList.add('hide');
    }, 200);
});


// Vedio Playing
    // Get the video modal
    var videoModal = document.getElementById('videoModal');
    var videoIframe = document.getElementById('video');

    // When the modal is opened
    videoModal.addEventListener('show.bs.modal', function (event) {
        var button = event.relatedTarget; // Button that triggered the modal
        var videoSrc = button.getAttribute('data-src'); // Get video URL from data-src
        videoIframe.src = videoSrc; // Set iframe src to the video URL
    });

    // When the modal is closed
    videoModal.addEventListener('hidden.bs.modal', function () {
        videoIframe.src = ''; // Remove the video URL to stop playback
    });

    (function ($) {
        
    
    
        // Testimonial carousel
    
        $(".testimonial-carousel").owlCarousel({
            autoplay: true,
            smartSpeed: 1500,
            center: true,
            dots: true,
            loop: true,
            margin: 50,
            responsiveClass: true,
            responsive: {
                0:{
                    items:1
                },
                576:{
                    items:1
                },
                768:{
                    items:2
                },
                992:{
                    items:2
                },
                1200:{
                    items:3
                }
            }
        });

        // Modal Video
    $(document).ready(function () {
        var $videoSrc;
        $('.btn-play').click(function () {
            $videoSrc = $(this).data("src");
        });
        console.log($videoSrc);

        $('#videoModal').on('shown.bs.modal', function (e) {
            $("#video").attr('src', $videoSrc + "?autoplay=1&amp;modestbranding=1&amp;showinfo=0");
        })

        $('#videoModal').on('hide.bs.modal', function (e) {
            $("#video").attr('src', $videoSrc);
        })
    });
    
    
    
    
    })(jQuery);
    

    
    document.addEventListener('DOMContentLoaded', () => {
        const toggler = document.querySelector('.navbar-toggler');
        const collapse = document.querySelector('#navbarCollapse');

        toggler.addEventListener('click', () => {
            collapse.classList.toggle('show');
        });
    });
    
    
