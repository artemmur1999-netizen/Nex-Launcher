
const loader = document.getElementById("loader");
const version = document.getElementById("version");
const play = document.getElementById("play");
const status = document.getElementById("status");

async function LoadVersions() {
    try {
        const versions = await eel.GetVersions()();

        version.innerHTML = "";

        versions.forEach(id => {
            const option = document.createElement("option");

            option.value = id;
            option.textContent = id;

            version.appendChild(option);
        });

        status.textContent = "Ready to play";
    } catch (e) {
        version.innerHTML = '<option value="">Failed to load</option>';
        status.textContent = "Failed to load versions";
    }
}

async function RunGame() {
    if (!version.value) return;

    play.disabled = true;
    status.textContent = "Launching Minecraft...";

    try {
        await eel.RunGame(
            version.value,
            loader.value
        )();

        status.textContent = "Starting...";
    } catch (e) {
        status.textContent = "Launch failed";
    } finally {
        play.disabled = false;
    }
}

play.addEventListener("click", RunGame);

LoadVersions();
