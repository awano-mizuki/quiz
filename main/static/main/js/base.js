const shareBtn = document.getElementById('share-btn');

shareBtn.addEventListener('click', async () => {
// ブラウザがWeb Share APIに対応しているかチェック
if (navigator.share) {
    try {
    await navigator.share({
        title: document.title,        // ページのタイトル
        text: 'クイズだよ！', // 一緒に送るメッセージ（任意）
        url: window.location.href     // 現在のページURL（または {{ request.build_absolute_uri }} ）
    });
    } catch (err) {
    // ユーザーが共有をキャンセルしたときなどはここに来る
    console.log('共有がキャンセルされました', err);
    }
} else {
    // PCのChromeなど、非対応ブラウザ向けの処理（クリップボードにコピーなど）
    await navigator.clipboard.writeText(window.location.href);
    alert('URLをクリップボードにコピーしました！');
}
});

(() => {
    const settingsButton = document.querySelector("#settings-button");
    const settingsMenu = document.querySelector("#settings-menu");

    settingsButton.addEventListener('click',() => {
        settingsMenu.hidden = !settingsMenu.hidden;
    });

    document.addEventListener("click", (event) => {
        const clickedMenu = settingsMenu.contains(event.target);
        const clickedButton = settingsButton.contains(event.target);
        if (!clickedMenu && !clickedButton) {
            settingsMenu.hidden = true;
        }
    });

    document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
            settingsMenu.hidden = true;
        }
    });

    const themeToggle = document.querySelector("#theme-toggle");
    
    const applyTheme = (isDark) => {
        document.documentElement.classList.toggle("dark-mode", isDark);
        themeToggle.checked = isDark;
    };

    applyTheme(localStorage.getItem("theme") === "dark");
    
    themeToggle.addEventListener("change", () => {
        applyTheme(themeToggle.checked);
        if (themeToggle.checked) {
            localStorage.setItem("theme", "dark");
        } else {
            localStorage.setItem("theme", "light");
        }
    });
})();

