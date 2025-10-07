const preview = document.getElementById("video");
const input = document.getElementById("videoInput");
const uploadBtn = document.getElementById("btnUpload");
const editBtn = document.getElementById("confirm");
const hint = document.getElementById("hint");
const option = document.querySelectorAll(".option");

function showHint() {
    hint.style.display = "flex";
}

function hideHint(){
    hint.style.display = "none";
}

option.forEach(allBtn => {
    allBtn.disabled = true;
})

const bgOption = document.querySelectorAll("button.bg");
bgOption.forEach(bgBtn => {
    bgBtn.addEventListener("click", () => {
        bgOption.forEach(allBtn => allBtn.classList.remove("active"));
        bgBtn.classList.add("active");
    })
})

const adOption = document.querySelectorAll("button.ad");
adOption.forEach(adBtn => {
    adBtn.addEventListener("click", () => {
        adOption.forEach(allBtn => allBtn.classList.remove("active"));
        adBtn.classList.add("active");
    })
})

uploadBtn.addEventListener("click", () => {
    input.click();
});

let uploadedFile = null;

// sync v.s async

input.addEventListener("change", async(e) =>{
    // upload
    const file = e.target.files[0];
    const uploadForm = new FormData();
    // file: name, value
    uploadForm.append("video", file);

    const uploadResp = await fetch("/upload", {
        method: "POST",
        body: uploadForm
    });

    const uploadData = await uploadResp.json();
    // console.log("Server response:", uploadData);

    uploadedFile = uploadData.filename;
    preview.src = uploadData.url;
    preview.play();

    option.forEach(allBtn => {
        allBtn.disabled = false;
        allBtn.classList.remove("active");
    })

    const originBg = document.querySelector('.bg[value="origin"]');
    originBg.classList.add("active");

    const originAd = document.querySelector('.ad[value="origin"]');
    originAd.classList.add("active");
})

editBtn.addEventListener("click", async() =>{
    
    const bg = document.querySelector(".bg.active");
    const ad = document.querySelector(".ad.active");

    const editForm = new FormData();
    editForm.append("bg", bg.value);
    editForm.append("ad", ad.value);
    editForm.append("uploaded_video", uploadedFile);

    showHint();
    uploadBtn.disabled = true;
    editBtn.disabled = true;

    try{
        const editResp = await fetch("/edit", {
            method: "POST",
            body: editForm
        });

        const editData = await editResp.json();
        // console.log(editData.url);

        preview.src = editData.url;
        preview.play();

    }finally{
        hideHint();
        uploadBtn.disabled = false;
        editBtn.disabled = false;
    }

});
