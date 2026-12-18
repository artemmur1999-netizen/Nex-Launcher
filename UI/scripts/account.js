async function Input(id, func){
    document.getElementById(id).value = await func()();
}

Input("UserNameIn", eel.GetNickName);
Input("UUIDIn", eel.GetUUID);
Input("TokenIn", eel.GetToken);