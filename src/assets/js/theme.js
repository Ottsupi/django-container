const allowedThemes = ["light", "dark"];
const darkMediaQuery = window.matchMedia("(prefers-color-scheme: dark)");

/**
 * Resolves a stored theme preference into a concrete class name ("light" or "dark").
 */
function resolveTheme(theme, isSystemDark) {
    if (theme === "system") {
        return isSystemDark ? "dark" : "light";
    }
    if (allowedThemes.includes(theme)) {
        return theme;
    }
    return null;
}

/**
 * Applies only the target theme class to <html> without wiping other classes.
 */
function applyThemeClass(resolvedTheme) {
    document.documentElement.classList.remove(...allowedThemes);
    if (resolvedTheme) {
        document.documentElement.classList.add(resolvedTheme);
    }
}

// Immediately set the theme before first paint (Anti-FOUC)
(function () {
    const stored = localStorage.getItem("theme") || "system";
    const resolved = resolveTheme(stored, darkMediaQuery.matches);

    if (resolved) {
        applyThemeClass(resolved);
    } else {
        localStorage.removeItem("theme");
        applyThemeClass(resolveTheme("system", darkMediaQuery.matches));
    }
})();

/**
 * Theme handler for Tailwind + Alpine.js. Applies the theme name to <head> as a class.
 *
 * ## Usage
 * Toggle between light and dark (automatically snapping to "system" when matching OS):
 * ```html
 * <button x-data @click="$store.theme.toggleTheme()">Toggle</button>
 * ```
 *
 * Check the resolved theme for icons (handles "system" automatically):
 * ```html
 * <template x-if="$store.theme.effectiveTheme === 'dark'">...</template>
 * ```
 */
document.addEventListener("alpine:init", () => {
    Alpine.store("theme", {
        current: localStorage.getItem("theme") || "system",
        isSystemDark: darkMediaQuery.matches,
        allowedThemes,

        get effectiveTheme() {
            return (
                resolveTheme(this.current, this.isSystemDark) ||
                (this.isSystemDark ? "dark" : "light")
            );
        },

        init() {
            // React live when the OS switches between light and dark mode
            darkMediaQuery.addEventListener("change", (event) => {
                this.isSystemDark = event.matches;
                if (this.current === "system") {
                    this.apply();
                }
            });
        },

        apply() {
            const resolved = resolveTheme(this.current, this.isSystemDark);

            if (resolved) {
                applyThemeClass(resolved);
            } else {
                // Recover cleanly if localStorage was tampered with
                localStorage.removeItem("theme");
                this.current = "system";
                applyThemeClass(this.effectiveTheme);
            }
        },

        set(newTheme) {
            if (
                newTheme !== "system" &&
                !this.allowedThemes.includes(newTheme)
            ) {
                return;
            }
            this.current = newTheme;
            localStorage.setItem("theme", newTheme);
            this.apply();
        },

        // Switches between system and the opposite theme
        toggleTheme() {
            const target = this.effectiveTheme === "dark" ? "light" : "dark";
            const matchesSystem =
                (target === "dark" && this.isSystemDark) ||
                (target === "light" && !this.isSystemDark);

            this.set(matchesSystem ? "system" : target);
        },
    });
});
