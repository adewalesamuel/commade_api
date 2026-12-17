responses = {
    "index": {
        200: {
            "content": {
                "application/json": {
                "example": {
                        "success": True,
                        "data": {}
                    }
                }
            }
        },
    },
    422: {},
}

request = {
    "store": {
        "profil_img_url": "",
        "logo_img_url": "",
        "name": "",
        "email": "",
        "address": "",
        "phone_number": "",
        "password": "",
    }
}