$(document).ready(function(){

    const session_id =
        localStorage.getItem("session_id");

    if(!session_id){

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
                SessionID: session_id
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
                    "Unauthorized Session" +
                    "</p>"
                );
            }
        });
    });

    $('#logout-btn').click(function(){

        $.ajax({

            url: "/logout/",
            type: "POST",

            headers: {
                SessionID: session_id
            },

            success: function(){

                localStorage.removeItem("session_id");
                localStorage.removeItem("username");

                window.location.href = "/";
            },

            error: function(){

                localStorage.removeItem("session_id");
                localStorage.removeItem("username");

                window.location.href = "/";
            }
        });
    });

});