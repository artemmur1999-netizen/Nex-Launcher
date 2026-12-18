function SwitchPage(url){
    document.getElementById("page").src = url;
}

function Home(){
    SwitchPage("home.html");
}

function Account(){
    SwitchPage("account.html");
}

document.getElementById("home").addEventListener("click", Home);
document.getElementById("account").addEventListener("click", Account);

Home();