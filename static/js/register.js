$(document).ready(function(){

    const sessionId = localStorage.getItem("session_id");

    if(sessionId){

        $.ajax({

            url: "/check-session/",
            type: "GET",

            headers: {
                SessionID: sessionId
            },

            success: function(response){

                if(response.valid){

                    window.location.href = "/profile/";
                }
            }
        });
    }

    $('#register-form').submit(function(e){

        e.preventDefault();

        $.ajax({

            url: "/register/",
            type: "POST",

            data: {
                username: $('#username').val(),
                email: $('#email').val(),
                password1: $('#password1').val(),
                password2: $('#password2').val(),
                csrfmiddlewaretoken: $('[name=csrfmiddlewaretoken]').val()
            },

            success: function(response){

                if(response.status === "success"){

                    window.location.href =
                        response.redirect_url;

                }else{

                    $('#msg').html(
                        "<p style='color:red'>" +
                        response.message +
                        "</p>"
                    );
                }
            },

            error: function(){

                $('#msg').html(
                    "<p style='color:red'>Something went wrong</p>"
                );
            }
        });
    });

});