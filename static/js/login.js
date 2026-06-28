$(document).ready(function(){

    const sessionId = localStorage.getItem("session_id");

    if(sessionId){

        $.ajax({

            url: "/check-session/",
            type: "GET",

            headers: {
                "SessionID": sessionId
            },

            success: function(response){

                if(response.valid){

                    window.location.href = "/profile/";
                }
            }
        });
    }

    $('#login-form').submit(function(e){

        e.preventDefault();

        $.ajax({

            url: "/",
            type: "POST",

            data: {
                username: $('#username').val(),
                password: $('#password').val(),
                csrfmiddlewaretoken: $('[name=csrfmiddlewaretoken]').val()
            },

            success: function(response){

                if(response.status === "success"){

                    localStorage.setItem(
                        "session_id",
                        response.session_id
                    );

                    localStorage.setItem(
                        "username",
                        response.username
                    );

                    window.location.href =
                        response.redirect_url;

                }else{

                    $('#msg').html(
                        "<p class='text-danger'>" +
                        response.message +
                        "</p>"
                    );
                }
            },

            error: function(){

                $('#msg').html(
                    "<p class='text-danger'>Something went wrong</p>"
                );
            }
        });
    });

});