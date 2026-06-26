$(document).ready(function(){

    const token =
        localStorage.getItem("access_token");

    if(!token){

        window.location.href = "/";
        return;
    }

    const username =
        localStorage.getItem("username");

    $("#welcome-user").text(
        "Welcome " + username
    );

    $('#profile-form').submit(function(e){

        e.preventDefault();

        $.ajax({

            url: "/api/profile/",
            type: "POST",

            headers: {
                Authorization:
                    "Bearer " + token
            },

            data: {
                age: $('#age').val(),
                dob: $('#dob').val(),
                contact: $('#contact').val(),
                address: $('#address').val(),
                csrfmiddlewaretoken:
                    $('[name=csrfmiddlewaretoken]').val()
            },

            success: function(response){

                $('#msg').html(
                    "<p class='text-success'>" +
                    response.message +
                    "</p>"
                );
            },

            error: function(){

                $('#msg').html(
                    "<p class='text-danger'>" +
                    "Unauthorized or Token Expired" +
                    "</p>"
                );
            }
        });
    });

    $('#logout-btn').click(function(){

        localStorage.removeItem("access_token");
        localStorage.removeItem("refresh_token");
        localStorage.removeItem("username");

        window.location.href = "/";
    });

});