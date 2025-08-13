select User {
    id,
    tag_type,
    password,
    reset_password,
    use_token,
    first_access,
} filter .email = <str>$email limit 1;
