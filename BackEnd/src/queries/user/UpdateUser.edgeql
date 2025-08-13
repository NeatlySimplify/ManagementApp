with user:= global current_user,
update user set{
    name:= <optional str>$name ?? .name,
    password:= <optional str>$password ?? .password,
    use_token:= <optional bool>$use_token ?? .use_token,
    reset_password := <optional uuid>$reset_password ?? .reset_password
}
