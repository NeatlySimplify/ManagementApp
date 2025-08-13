with user:= global current_user,
select (update user set {use_token:=true}){reset_password}
