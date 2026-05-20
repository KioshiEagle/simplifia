(() => {
  const STORAGE_KEY = "simplifia_language";
  const DEV_MODE_KEY = "simplifia_dev_mode";
  const LANGUAGE_QUERY_PARAM = "lang";
  const DEV_QUERY_PARAM = "dev";
  const DEFAULT_LANGUAGE = "fr";
  const RTL_LANGUAGES = new Set(["ar"]);
  const LANGUAGE_NAMES = {
    fr: "Français",
    en: "English",
    es: "Español",
    ar: "العربية"
  };
  const TRANSLATIONS = {
    fr: {
      common: {
        devMode: "Mode dev"
      },
      index: {
        browserTitle: "Simplifia",
        voiceGuidance: "Guidage audio spatialisé",
        intro: "Sélectionnez une méthode pour analyser et simplifier votre document officiel.",
        takePhoto: "Prendre en photo",
        pasteText: "Coller un texte",
        privacyNote: "Anonyme et sans sauvegarde",
        navHome: "Accueil",
        navScanners: "Scanners",
        navHelp: "Aide",
        footerLegal: "Mentions légales",
        footerAccessibility: "Accessibilité",
        footerPrivacy: "Données personnelles"
      },
      loader: {
        browserTitle: "Simplifia",
        title: "Simplifia",
        subtitle: "Analyse en cours...",
        step1: "Extraction du texte",
        step2: "Anonymisation de vos données (RGPD)",
        step3: "Synthèse par l'IA souveraine",
        secureConnection: "Connexion sécurisée"
      },
      second: {
        browserTitle: "Simplifia",
        headerTitle: "Simplifia",
        summaryLabel: "Résumé simplifié de votre document",
        documentTitle: "Avis de mise en demeure",
        problemTitle: "Le problème",
        problemBody: "L'administration indique qu'il manque des documents justificatifs pour finaliser votre dossier d'aide au logement pour l'année en cours. Sans ces documents, vos droits pourraient être suspendus.",
        solutionTitle: "La solution",
        solutionBody: "Vous devez envoyer la copie de votre dernier avis d'imposition et une quittance de loyer récente datant de moins de 3 mois.",
        deadlineTitle: "Le délai",
        deadlineIntro: "Vous avez jusqu'au",
        deadlineDate: "15 Octobre 2024",
        deadlineSuffix: "pour fournir ces documents.",
        deadlineBadge: "Action requise rapidement",
        nextSteps: "Voir les démarches"
      },
      three: {
        browserTitle: "Simplifia",
        headerTitle: "Simplifia",
        replyTemplateTitle: "Modèle de réponse",
        replyTemplateBody: "Madame, Monsieur,\n\nSuite à votre courrier en date du [Date], je vous informe que les documents demandés ont bien été téléversés sur mon espace personnel.\n\nJe reste à votre entière disposition pour tout complément d'information.\n\nCordialement,\n[Votre Nom]",
        copyButton: "Copier",
        copyFeedback: "Texte copié dans le presse-papiers.",
        helpTitle: "Besoin d'aide en personne ?",
        openUntil: "Ouvert jusqu'à 17h00",
        directions: "S'y rendre"
      }
    },
    en: {
      common: {
        devMode: "Dev mode"
      },
      index: {
        browserTitle: "Simplifia",
        voiceGuidance: "Spatial audio guidance",
        intro: "Choose a method to analyse and simplify your official document.",
        takePhoto: "Take a photo",
        pasteText: "Paste text",
        privacyNote: "Anonymous and not stored",
        navHome: "Home",
        navScanners: "Scans",
        navHelp: "Help",
        footerLegal: "Legal notice",
        footerAccessibility: "Accessibility",
        footerPrivacy: "Personal data"
      },
      loader: {
        browserTitle: "Simplifia",
        title: "Simplifia",
        subtitle: "Analysis in progress...",
        step1: "Text extraction",
        step2: "Personal data anonymisation (GDPR)",
        step3: "Summary by sovereign AI",
        secureConnection: "Secure connection"
      },
      second: {
        browserTitle: "Simplifia",
        headerTitle: "Simplifia",
        summaryLabel: "Plain-language summary of your document",
        documentTitle: "Formal notice",
        problemTitle: "The issue",
        problemBody: "The administration indicates that supporting documents are missing to finalise your housing assistance file for the current year. Without these documents, your entitlements may be suspended.",
        solutionTitle: "The solution",
        solutionBody: "You must send a copy of your latest tax notice and a recent rent receipt dated less than 3 months ago.",
        deadlineTitle: "The deadline",
        deadlineIntro: "You have until",
        deadlineDate: "15 October 2024",
        deadlineSuffix: "to submit these documents.",
        deadlineBadge: "Action required soon",
        nextSteps: "See next steps"
      },
      three: {
        browserTitle: "Simplifia",
        headerTitle: "Simplifia",
        replyTemplateTitle: "Reply template",
        replyTemplateBody: "Dear Sir or Madam,\n\nFollowing your letter dated [Date], I confirm that the requested documents have been uploaded to my personal account.\n\nI remain at your disposal for any additional information.\n\nYours faithfully,\n[Your Name]",
        copyButton: "Copy",
        copyFeedback: "Text copied to the clipboard.",
        helpTitle: "Need in-person help?",
        openUntil: "Open until 5:00 pm",
        directions: "Get directions"
      }
    },
    es: {
      common: {
        devMode: "Modo dev"
      },
      index: {
        browserTitle: "Simplifia",
        voiceGuidance: "Guía de audio espacial",
        intro: "Seleccione un método para analizar y simplificar su documento oficial.",
        takePhoto: "Tomar una foto",
        pasteText: "Pegar un texto",
        privacyNote: "Anónimo y sin guardar",
        navHome: "Inicio",
        navScanners: "Escaneos",
        navHelp: "Ayuda",
        footerLegal: "Avisos legales",
        footerAccessibility: "Accesibilidad",
        footerPrivacy: "Datos personales"
      },
      loader: {
        browserTitle: "Simplifia",
        title: "Simplifia",
        subtitle: "Análisis en curso...",
        step1: "Extracción del texto",
        step2: "Anonimización de sus datos (RGPD)",
        step3: "Síntesis mediante IA soberana",
        secureConnection: "Conexión segura"
      },
      second: {
        browserTitle: "Simplifia",
        headerTitle: "Simplifia",
        summaryLabel: "Resumen simplificado de su documento",
        documentTitle: "Requerimiento formal",
        problemTitle: "El problema",
        problemBody: "La administración indica que faltan documentos justificativos para finalizar su expediente de ayuda a la vivienda del año en curso. Sin estos documentos, sus derechos podrían suspenderse.",
        solutionTitle: "La solución",
        solutionBody: "Debe enviar una copia de su último aviso fiscal y un recibo de alquiler reciente con menos de 3 meses de antigüedad.",
        deadlineTitle: "El plazo",
        deadlineIntro: "Tiene hasta el",
        deadlineDate: "15 de octubre de 2024",
        deadlineSuffix: "para presentar estos documentos.",
        deadlineBadge: "Acción requerida pronto",
        nextSteps: "Ver trámites"
      },
      three: {
        browserTitle: "Simplifia",
        headerTitle: "Simplifia",
        replyTemplateTitle: "Modelo de respuesta",
        replyTemplateBody: "Señora, Señor:\n\nTras su carta de fecha [Fecha], le informo de que los documentos solicitados ya se han cargado en mi espacio personal.\n\nQuedo a su disposición para cualquier información adicional.\n\nAtentamente,\n[Su nombre]",
        copyButton: "Copiar",
        copyFeedback: "Texto copiado al portapapeles.",
        helpTitle: "¿Necesita ayuda en persona?",
        openUntil: "Abierto hasta las 17:00",
        directions: "Cómo llegar"
      }
    },
    ar: {
      common: {
        devMode: "وضع التطوير"
      },
      index: {
        browserTitle: "Simplifia",
        voiceGuidance: "إرشاد صوتي مكاني",
        intro: "اختر طريقة لتحليل مستندك الرسمي وتبسيطه.",
        takePhoto: "التقاط صورة",
        pasteText: "لصق نص",
        privacyNote: "مجهول ومن دون حفظ",
        navHome: "الرئيسية",
        navScanners: "المسح",
        navHelp: "المساعدة",
        footerLegal: "الإشعارات القانونية",
        footerAccessibility: "إمكانية الوصول",
        footerPrivacy: "البيانات الشخصية"
      },
      loader: {
        browserTitle: "Simplifia",
        title: "Simplifia",
        subtitle: "جار التحليل...",
        step1: "استخراج النص",
        step2: "إخفاء بياناتك الشخصية (RGPD)",
        step3: "تلخيص بواسطة ذكاء اصطناعي سيادي",
        secureConnection: "اتصال آمن"
      },
      second: {
        browserTitle: "Simplifia",
        headerTitle: "Simplifia",
        summaryLabel: "ملخص مبسط لمستندك",
        documentTitle: "إنذار رسمي",
        problemTitle: "المشكلة",
        problemBody: "تشير الإدارة إلى وجود مستندات داعمة ناقصة لاستكمال ملف مساعدة السكن الخاص بك للسنة الحالية. ومن دون هذه المستندات قد يتم تعليق حقوقك.",
        solutionTitle: "الحل",
        solutionBody: "يجب عليك إرسال نسخة من آخر إشعار ضريبي وإيصال إيجار حديث لا يتجاوز عمره ثلاثة أشهر.",
        deadlineTitle: "المهلة",
        deadlineIntro: "لديك مهلة حتى",
        deadlineDate: "15 أكتوبر 2024",
        deadlineSuffix: "لتقديم هذه المستندات.",
        deadlineBadge: "إجراء مطلوب بسرعة",
        nextSteps: "عرض الإجراءات"
      },
      three: {
        browserTitle: "Simplifia",
        headerTitle: "Simplifia",
        replyTemplateTitle: "نموذج رد",
        replyTemplateBody: "السيدة، السيد،\n\nإشارة إلى رسالتكم المؤرخة في [التاريخ]، أؤكد أن المستندات المطلوبة قد تم تحميلها على مساحتي الشخصية.\n\nوأبقى رهن إشارتكم لأي معلومات إضافية.\n\nمع خالص التحية،\n[اسمك]",
        copyButton: "نسخ",
        copyFeedback: "تم نسخ النص إلى الحافظة.",
        helpTitle: "هل تحتاج إلى مساعدة حضورية؟",
        openUntil: "مفتوح حتى 17:00",
        directions: "الذهاب إلى هناك"
      }
    }
  };

  let currentLanguage = getInitialLanguage();
  let currentDevMode = getInitialDevMode();
  let languageListenersBound = false;

  function isSupportedLanguage(language) {
    return Object.prototype.hasOwnProperty.call(LANGUAGE_NAMES, language);
  }

  function parseBooleanParam(value) {
    return value === "1" || value === "true";
  }

  function getLanguageFromUrl() {
    try {
      const url = new URL(window.location.href);
      const language = url.searchParams.get(LANGUAGE_QUERY_PARAM);
      return isSupportedLanguage(language) ? language : null;
    } catch (_error) {
      return null;
    }
  }

  function getDevModeFromUrl() {
    try {
      const url = new URL(window.location.href);
      const devMode = url.searchParams.get(DEV_QUERY_PARAM);

      if (devMode === null) {
        return null;
      }

      return parseBooleanParam(devMode);
    } catch (_error) {
      return null;
    }
  }

  function getInitialLanguage() {
    return getLanguageFromUrl() ?? getStoredLanguage();
  }

  function getInitialDevMode() {
    return getDevModeFromUrl() ?? getStoredDevMode();
  }

  function buildAppUrl(path, options = {}) {
    const url = new URL(path, window.location.href);
    const language = options.language ?? currentLanguage;
    const devMode = options.devMode ?? currentDevMode;

    url.searchParams.set(LANGUAGE_QUERY_PARAM, language);

    if (devMode) {
      url.searchParams.set(DEV_QUERY_PARAM, "1");
    } else {
      url.searchParams.delete(DEV_QUERY_PARAM);
    }

    return url.toString();
  }

  function syncStateInUrl() {
    try {
      const url = new URL(window.location.href);
      url.searchParams.set(LANGUAGE_QUERY_PARAM, currentLanguage);

      if (currentDevMode) {
        url.searchParams.set(DEV_QUERY_PARAM, "1");
      } else {
        url.searchParams.delete(DEV_QUERY_PARAM);
      }

      if (url.toString() !== window.location.href) {
        window.history.replaceState({}, "", url);
      }
    } catch (_error) {
      // Ignore URL sync errors in limited preview contexts.
    }
  }

  function getStoredLanguage() {
    try {
      const storedLanguage = window.localStorage.getItem(STORAGE_KEY);
      return isSupportedLanguage(storedLanguage)
        ? storedLanguage
        : DEFAULT_LANGUAGE;
    } catch (_error) {
      return DEFAULT_LANGUAGE;
    }
  }

  function setStoredLanguage(language) {
    try {
      window.localStorage.setItem(STORAGE_KEY, language);
    } catch (_error) {
      // Ignore storage errors in static previews.
    }
  }

  function getStoredDevMode() {
    try {
      return window.localStorage.getItem(DEV_MODE_KEY) === "1";
    } catch (_error) {
      return false;
    }
  }

  function setStoredDevMode(enabled) {
    try {
      window.localStorage.setItem(DEV_MODE_KEY, enabled ? "1" : "0");
    } catch (_error) {
      // Ignore storage errors in static previews.
    }
  }

  function getTranslationValue(language, key) {
    return key.split(".").reduce((value, part) => {
      if (value && Object.prototype.hasOwnProperty.call(value, part)) {
        return value[part];
      }
      return undefined;
    }, TRANSLATIONS[language]);
  }

  function translate(key, language = currentLanguage) {
    return (
      getTranslationValue(language, key) ??
      getTranslationValue(DEFAULT_LANGUAGE, key) ??
      key
    );
  }

  function updateTranslatedText(language) {
    document.documentElement.lang = language;
    document.documentElement.dir = RTL_LANGUAGES.has(language) ? "rtl" : "ltr";

    document.querySelectorAll("[data-i18n]").forEach((element) => {
      element.textContent = translate(element.dataset.i18n, language);
    });
  }

  function closeAllLanguageMenus() {
    document.querySelectorAll("[data-language-selector]").forEach((selector) => {
      const menu = selector.querySelector("[data-language-menu]");
      const trigger = selector.querySelector("[data-language-trigger]");

      if (menu) {
        menu.classList.add("hidden");
      }

      if (trigger) {
        trigger.setAttribute("aria-expanded", "false");
      }
    });
  }

  function updateLanguageSelectors(language) {
    document.querySelectorAll("[data-language-current-label]").forEach((label) => {
      label.textContent = LANGUAGE_NAMES[language];
    });

    document.querySelectorAll("[data-language-option]").forEach((option) => {
      const isActive = option.dataset.languageOption === language;
      const badge = option.querySelector("[data-language-badge]");
      const check = option.querySelector("[data-language-check]");

      option.classList.toggle("bg-surface-container-low", isActive);
      option.classList.toggle("text-navy-blue", isActive);
      option.setAttribute("aria-pressed", isActive ? "true" : "false");

      if (badge) {
        badge.classList.toggle("bg-transparent", !isActive);
        badge.classList.toggle("border-outline", !isActive);
        badge.classList.toggle("text-on-surface-variant", !isActive);
        badge.classList.toggle("bg-navy-blue", isActive);
        badge.classList.toggle("border-navy-blue", isActive);
        badge.classList.toggle("text-white", isActive);
      }

      if (check) {
        check.classList.toggle("invisible", !isActive);
      }
    });
  }

  function updateAppLinks() {
    document.querySelectorAll("[data-app-link]").forEach((element) => {
      const targetPath = element.dataset.appLink;
      const href = buildAppUrl(targetPath);

      if (element instanceof HTMLAnchorElement) {
        element.href = href;
      } else {
        element.dataset.appHref = href;
      }
    });
  }

  function updateDevModeToggles() {
    document.querySelectorAll("[data-dev-mode-toggle]").forEach((button) => {
      button.setAttribute("aria-pressed", currentDevMode ? "true" : "false");
      button.style.backgroundColor = currentDevMode ? "#000091" : "#fcf9f8";
      button.style.borderColor = currentDevMode ? "#000091" : "#c6c5d6";
      button.style.color = currentDevMode ? "#ffffff" : "#000091";
      button.style.boxShadow = currentDevMode ? "0 1px 2px rgba(0, 0, 0, 0.08)" : "none";
    });
  }

  function setLanguage(language) {
    if (!isSupportedLanguage(language)) {
      return;
    }

    currentLanguage = language;
    setStoredLanguage(language);
    syncStateInUrl();
    updateTranslatedText(language);
    updateLanguageSelectors(language);
    updateAppLinks();
    closeAllLanguageMenus();
    document.dispatchEvent(
      new CustomEvent("app:languagechange", {
        detail: { language }
      })
    );
  }

  function setDevMode(enabled) {
    currentDevMode = Boolean(enabled);
    setStoredDevMode(currentDevMode);
    syncStateInUrl();
    updateDevModeToggles();
    updateAppLinks();
    document.dispatchEvent(
      new CustomEvent("app:devmodechange", {
        detail: { devMode: currentDevMode }
      })
    );
  }

  function navigate(path, options = {}) {
    window.location.href = buildAppUrl(path, options);
  }

  function bindLanguageSelectors() {
    if (!languageListenersBound) {
      document.addEventListener("click", (event) => {
        if (!(event.target instanceof Element) || !event.target.closest("[data-language-selector]")) {
          closeAllLanguageMenus();
        }
      });

      document.addEventListener("keydown", (event) => {
        if (event.key === "Escape") {
          closeAllLanguageMenus();
        }
      });

      languageListenersBound = true;
    }

    document.querySelectorAll("[data-language-selector]").forEach((selector) => {
      const trigger = selector.querySelector("[data-language-trigger]");
      const menu = selector.querySelector("[data-language-menu]");

      if (!trigger || !menu || trigger.dataset.bound === "true") {
        return;
      }

      trigger.dataset.bound = "true";

      trigger.addEventListener("click", (event) => {
        event.stopPropagation();
        const shouldOpen = menu.classList.contains("hidden");
        closeAllLanguageMenus();

        if (shouldOpen) {
          menu.classList.remove("hidden");
          trigger.setAttribute("aria-expanded", "true");
        }
      });

      menu.querySelectorAll("[data-language-option]").forEach((option) => {
        option.addEventListener("click", () => {
          setLanguage(option.dataset.languageOption);
        });
      });
    });
  }

  function bindDevModeToggles() {
    document.querySelectorAll("[data-dev-mode-toggle]").forEach((button) => {
      if (button.dataset.devModeBound === "true") {
        return;
      }

      button.dataset.devModeBound = "true";
      button.addEventListener("click", () => {
        setDevMode(!currentDevMode);
      });
    });
  }

  function bindAppActions() {
    document.querySelectorAll("[data-app-link]").forEach((element) => {
      if (element instanceof HTMLAnchorElement || element.dataset.appLinkBound === "true") {
        return;
      }

      element.dataset.appLinkBound = "true";
      element.addEventListener("click", () => {
        navigate(element.dataset.appLink);
      });
    });

    document.querySelectorAll("[data-primary-action='take-photo']").forEach((button) => {
      if (button.dataset.primaryActionBound === "true") {
        return;
      }

      button.dataset.primaryActionBound = "true";
      button.addEventListener("click", () => {
        if (currentDevMode) {
          const fileInput = document.querySelector("[data-dev-file-input]");

          if (fileInput instanceof HTMLInputElement) {
            fileInput.value = "";
            fileInput.click();
            return;
          }
        }

        navigate("loader.html");
      });
    });

    document.querySelectorAll("[data-primary-action='paste-text']").forEach((button) => {
      if (button.dataset.primaryActionBound === "true") {
        return;
      }

      button.dataset.primaryActionBound = "true";
      button.addEventListener("click", () => {
        navigate("loader.html");
      });
    });

    document.querySelectorAll("[data-dev-file-input]").forEach((input) => {
      if (input.dataset.devFileBound === "true") {
        return;
      }

      input.dataset.devFileBound = "true";
      input.addEventListener("change", () => {
        if (!(input instanceof HTMLInputElement) || !input.files || input.files.length === 0) {
          return;
        }

        navigate("loader.html");
      });
    });
  }

  function initialize() {
    syncStateInUrl();
    updateTranslatedText(currentLanguage);
    bindLanguageSelectors();
    bindDevModeToggles();
    bindAppActions();
    updateLanguageSelectors(currentLanguage);
    updateAppLinks();
    updateDevModeToggles();
  }

  window.GovAppI18n = {
    getLanguage: () => currentLanguage,
    setLanguage,
    t: translate,
    urlFor: buildAppUrl,
    navigate,
    isDevMode: () => currentDevMode,
    setDevMode,
    toggleDevMode: () => setDevMode(!currentDevMode)
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initialize, { once: true });
  } else {
    initialize();
  }
})();