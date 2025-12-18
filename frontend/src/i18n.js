import { reactive, computed } from 'vue'

const state = reactive({
  locale: localStorage.getItem('locale') || 'ru',
  messages: {
    ru: {
      nav: {
        home: 'Главная',
        haircuts: 'Стрижки',
        barbers: 'Барберы',
        bookings: 'Бронирования',
        profile: 'Профиль',
        login: 'Вход',
        register: 'Регистрация',
        logout: 'Выход'
      },
      hero: {
        title: 'Идеальная стрижка и AR примерка',
        subtitle: 'AI-анализ, рекомендации под форму лица и тип волос, онлайн-бронирование и каталог лучших барберов.',
        ctaPrimary: 'Подобрать стрижку',
        ctaSecondary: 'Познакомиться с барберами'
      },
      highlights: {
        ai: 'AI-анализ формы лица и волос',
        ar: 'AR примерка в один клик',
        booking: 'Онлайн-запись к барберу',
        catalog: 'Каталог стрижек и отзывов'
      },
      steps: {
        title: 'Как это работает',
        upload: 'Загрузите фото — AI определит форму лица и тип волос',
        choose: 'Получите подборку стрижек под ваш стиль',
        try: 'Примерьте в AR и забронируйте удобное время'
      },
      gallery: {
        title: 'Вдохновляйтесь идеями',
        caption: 'Актуальные мужские и женские стрижки, креативные образы и классика.'
      },
      metrics: {
        haircutsCount: 'стрижек в каталоге',
        barbersCount: 'барберов и салонов',
        rating: 'средний рейтинг'
      },
      common: {
        loading: 'Загрузка...',
        save: 'Сохранить',
        saving: 'Сохранение...',
        cancel: 'Отмена',
        create: 'Создать',
        error: 'Произошла ошибка'
      },
      dashboard: {
        title: 'Добро пожаловать',
        subtitle: 'Найдите идеальную стрижку с помощью AI анализа',
        uploadPhoto: 'Загрузить фото для AI анализа',
        cameraPhoto: 'Сделать фото с камеры',
        recommendationsTitle: 'Рекомендации для вас',
        noRecommendations: 'Загрузите фото для получения рекомендаций',
        uploadSuccess: 'Фото успешно загружено! Анализ завершен.',
        cameraSuccess: 'Фото с камеры загружено! Анализ завершен.',
        cameraError: 'Не удалось получить доступ к камере',
        uploadError: 'Ошибка загрузки фото'
      },
      haircutsPage: {
        eyebrow: 'Каталог',
        title: 'Стрижки и образы',
        lead: 'Подборка классики, фейдов, креатива и женских образов.',
        empty: 'Стрижки не найдены',
        searchPlaceholder: 'Поиск по названию, типу волос или форме лица',
        searchButton: 'Найти'
      },
      profilePage: {
        title: 'Мой профиль',
        emailLabel: 'Email',
        name: 'Имя',
        age: 'Возраст',
        gender: 'Пол',
        location: 'Локация',
        avatar: 'Аватар',
        cityPlaceholder: 'Город',
        success: 'Профиль успешно обновлен',
        error: 'Ошибка обновления профиля'
      },
      bookingPage: {
        title: 'Забронировать стрижку',
        selectHaircut: 'Выберите стрижку',
        selectBarber: 'Выберите барбера',
        date: 'Дата',
        time: 'Время',
        submit: 'Забронировать',
        submitting: 'Бронирование...',
        success: 'Бронирование успешно создано!',
        error: 'Ошибка создания бронирования'
      },
      myBookings: {
        title: 'Мои бронирования',
        loading: 'Загрузка...',
        empty: 'У вас пока нет бронирований',
        create: 'Создать бронирование',
        cancelQuestion: 'Вы уверены, что хотите отменить это бронирование?',
        cancelling: 'Отмена...',
        cancel: 'Отменить бронирование',
        cancelSuccess: 'Бронирование успешно отменено',
        cancelError: 'Ошибка отмены бронирования',
        loadError: 'Ошибка загрузки бронирований',
        date: 'Дата',
        time: 'Время',
        createdAt: 'Создано',
        barber: 'Барбер',
        status: {
          pending: 'Ожидает подтверждения',
          confirmed: 'Подтверждено',
          completed: 'Завершено',
          cancelled: 'Отменено'
        }
      },
      reviews: {
        title: 'Отзывы',
        leaveTitle: 'Оставить отзыв',
        ratingLabel: 'Оценка',
        ratingPlaceholder: 'Выберите оценку',
        commentLabel: 'Комментарий',
        commentPlaceholder: 'Ваш отзыв...',
        submit: 'Отправить отзыв',
        submitting: 'Отправка...',
        listTitle: 'Все отзывы',
        loading: 'Загрузка отзывов...',
        empty: 'Пока нет отзывов. Будьте первым!',
        success: 'Отзыв успешно добавлен',
        error: 'Ошибка отправки отзыва'
      },
      barbersPage: {
        eyebrow: 'Наши мастера',
        title: 'Барберы и стилисты',
        lead: 'Подберите барбера под свой стиль: классика, фейд, бритье, укладка.',
        book: 'Записаться'
      }
    },
    en: {
      nav: {
        home: 'Home',
        haircuts: 'Haircuts',
        barbers: 'Barbers',
        bookings: 'Bookings',
        profile: 'Profile',
        login: 'Login',
        register: 'Sign up',
        logout: 'Logout'
      },
      hero: {
        title: 'Perfect haircut with AI & AR try-on',
        subtitle: 'AI analysis, tailored recommendations, online booking, and a curated barber catalog.',
        ctaPrimary: 'Find my style',
        ctaSecondary: 'Meet the barbers'
      },
      highlights: {
        ai: 'AI face & hair analysis',
        ar: 'One-tap AR try-on',
        booking: 'Online booking',
        catalog: 'Haircut catalog & reviews'
      },
      steps: {
        title: 'How it works',
        upload: 'Upload a photo — AI detects face shape and hair type',
        choose: 'Get a shortlist of styles that fit you',
        try: 'Try in AR and book a time'
      },
      gallery: {
        title: 'Get inspired',
        caption: 'Trending men’s and women’s cuts, creative looks, and timeless classics.'
      },
      metrics: {
        haircutsCount: 'styles in catalog',
        barbersCount: 'barbers & salons',
        rating: 'average rating'
      },
      common: {
        loading: 'Loading...',
        save: 'Save',
        saving: 'Saving...',
        cancel: 'Cancel',
        create: 'Create',
        error: 'Something went wrong'
      },
      dashboard: {
        title: 'Welcome',
        subtitle: 'Find your perfect haircut with AI analysis',
        uploadPhoto: 'Upload photo for AI analysis',
        cameraPhoto: 'Take a photo with camera',
        recommendationsTitle: 'Recommendations for you',
        noRecommendations: 'Upload a photo to get recommendations',
        uploadSuccess: 'Photo uploaded successfully! Analysis completed.',
        cameraSuccess: 'Camera photo uploaded! Analysis completed.',
        cameraError: 'Could not access camera',
        uploadError: 'Error uploading photo'
      },
      haircutsPage: {
        eyebrow: 'Catalog',
        title: 'Haircuts & styles',
        lead: 'A selection of classics, fades, creative and women’s looks.',
        empty: 'No haircuts found',
        searchPlaceholder: 'Search by name, hair type or face shape',
        searchButton: 'Search'
      },
      profilePage: {
        title: 'My profile',
        emailLabel: 'Email',
        name: 'Name',
        age: 'Age',
        gender: 'Gender',
        location: 'Location',
        avatar: 'Avatar',
        cityPlaceholder: 'City',
        success: 'Profile updated successfully',
        error: 'Error updating profile'
      },
      bookingPage: {
        title: 'Book a haircut',
        selectHaircut: 'Select haircut',
        selectBarber: 'Select barber',
        date: 'Date',
        time: 'Time',
        submit: 'Book',
        submitting: 'Booking...',
        success: 'Booking created successfully!',
        error: 'Error creating booking'
      },
      myBookings: {
        title: 'My bookings',
        loading: 'Loading...',
        empty: 'You have no bookings yet',
        create: 'Create booking',
        cancelQuestion: 'Are you sure you want to cancel this booking?',
        cancelling: 'Cancelling...',
        cancel: 'Cancel booking',
        cancelSuccess: 'Booking cancelled successfully',
        cancelError: 'Error cancelling booking',
        loadError: 'Error loading bookings',
        date: 'Date',
        time: 'Time',
        createdAt: 'Created at',
        barber: 'Barber',
        status: {
          pending: 'Pending',
          confirmed: 'Confirmed',
          completed: 'Completed',
          cancelled: 'Cancelled'
        }
      },
      reviews: {
        title: 'Reviews',
        leaveTitle: 'Leave a review',
        ratingLabel: 'Rating',
        ratingPlaceholder: 'Select rating',
        commentLabel: 'Comment',
        commentPlaceholder: 'Your review...',
        submit: 'Send review',
        submitting: 'Sending...',
        listTitle: 'All reviews',
        loading: 'Loading reviews...',
        empty: 'No reviews yet. Be the first!',
        success: 'Review added successfully',
        error: 'Error sending review'
      },
      barbersPage: {
        eyebrow: 'Our team',
        title: 'Barbers & stylists',
        lead: 'Find a barber for your style: classics, fades, shaving, styling.',
        book: 'Book now'
      }
    },
    kk: {
      nav: {
        home: 'Басты бет',
        haircuts: 'Шаш үлгілері',
        barbers: 'Барберлер',
        bookings: 'Жазылулар',
        profile: 'Профиль',
        login: 'Кіру',
        register: 'Тіркелу',
        logout: 'Шығу'
      },
      hero: {
        title: 'Идеал шаш үлгісі және AR-қолданба',
        subtitle: 'AI талдау, бет пішіні мен шаш түріне сай ұсыныстар, онлайн жазылу және үздік барберлер.',
        ctaPrimary: 'Шаш үлгісін таңдау',
        ctaSecondary: 'Барберлермен танысу'
      },
      highlights: {
        ai: 'Бет пішіні мен шашты AI арқылы талдау',
        ar: 'Бір рет басып AR арқылы көру',
        booking: 'Онлайн жазылу',
        catalog: 'Шаш үлгілері мен пікірлер каталогы'
      },
      steps: {
        title: 'Қалай жұмыс істейді',
        upload: 'Фото жүктеңіз — AI бет пішіні мен шаш түрін анықтайды',
        choose: 'Өзіңізге сай шаш үлгілерінің тізімін алыңыз',
        try: 'AR арқылы көріп, ыңғайлы уақытқа жазылыңыз'
      },
      gallery: {
        title: 'Шабыт алыңыз',
        caption: 'Ерлер мен әйелдерге арналған заманауи және классикалық шаш үлгілері.'
      },
      metrics: {
        haircutsCount: 'каталогтағы шаш үлгілері',
        barbersCount: 'барберлер мен салондар',
        rating: 'орташа рейтинг'
      },
      common: {
        loading: 'Жүктелуде...',
        save: 'Сақтау',
        saving: 'Сақталуда...',
        cancel: 'Бас тарту',
        create: 'Жасау',
        error: 'Қате пайда болды'
      },
      dashboard: {
        title: 'Қош келдіңіз',
        subtitle: 'AI талдауы арқылы өзіңізге идеал шаш үлгісін табыңыз',
        uploadPhoto: 'AI талдауы үшін фото жүктеу',
        cameraPhoto: 'Камерадан фото түсіру',
        recommendationsTitle: 'Сізге арналған ұсыныстар',
        noRecommendations: 'Ұсыныстар алу үшін фото жүктеңіз',
        uploadSuccess: 'Фото сәтті жүктелді! Талдау аяқталды.',
        cameraSuccess: 'Камерадан фото сәтті жүктелді! Талдау аяқталды.',
        cameraError: 'Камераға қол жеткізу мүмкін болмады',
        uploadError: 'Фотоны жүктеу қатесі'
      },
      haircutsPage: {
        eyebrow: 'Каталог',
        title: 'Шаш үлгілері мен образдар',
        lead: 'Классика, фейд, креатив және әйелдерге арналған образдар.',
        empty: 'Шаш үлгілері табылмады',
        searchPlaceholder: 'Атауы, шаш түрі немесе бет пішіні бойынша іздеу',
        searchButton: 'Іздеу'
      },
      profilePage: {
        title: 'Менің профилім',
        emailLabel: 'Email',
        name: 'Аты',
        age: 'Жасы',
        gender: 'Жынысы',
        location: 'Орналасу',
        avatar: 'Аватар',
        cityPlaceholder: 'Қала',
        success: 'Профиль сәтті жаңартылды',
        error: 'Профильді жаңарту қатесі'
      },
      bookingPage: {
        title: 'Шаш қиюға жазылу',
        selectHaircut: 'Шаш үлгісін таңдаңыз',
        selectBarber: 'Барберді таңдаңыз',
        date: 'Күні',
        time: 'Уақыты',
        submit: 'Жазылу',
        submitting: 'Жазылу...',
        success: 'Жазылу сәтті құрылды!',
        error: 'Жазылу жасау қатесі'
      },
      myBookings: {
        title: 'Менің жазылуларым',
        loading: 'Жүктелуде...',
        empty: 'Әзірге жазылуларыңыз жоқ',
        create: 'Жазылу жасау',
        cancelQuestion: 'Бұл жазылуды болдырмауға сенімдісіз бе?',
        cancelling: 'Бас тартылуда...',
        cancel: 'Жазылуды болдырмау',
        cancelSuccess: 'Жазылу сәтті тоқтатылды',
        cancelError: 'Жазылуды болдырмау қатесі',
        loadError: 'Жазылуларды жүктеу қатесі',
        date: 'Күні',
        time: 'Уақыты',
        createdAt: 'Құрылған уақыты',
        barber: 'Барбер',
        status: {
          pending: 'Расталуда',
          confirmed: 'Расталды',
          completed: 'Аяқталды',
          cancelled: 'Бас тартылды'
        }
      },
      reviews: {
        title: 'Пікірлер',
        leaveTitle: 'Пікір қалдыру',
        ratingLabel: 'Баға',
        ratingPlaceholder: 'Бағаны таңдаңыз',
        commentLabel: 'Пікір',
        commentPlaceholder: 'Сіздің пікіріңіз...',
        submit: 'Пікір жіберу',
        submitting: 'Жіберілуде...',
        listTitle: 'Барлық пікірлер',
        loading: 'Пікірлер жүктелуде...',
        empty: 'Әзірге пікірлер жоқ. Бірінші болып пікір қалдырыңыз!',
        success: 'Пікір сәтті қосылды',
        error: 'Пікір жіберу қатесі'
      },
      barbersPage: {
        eyebrow: 'Біздің шеберлер',
        title: 'Барберлер мен стилистер',
        lead: 'Өз стиліңізге сай барберді таңдаңыз: классика, фейд, қыру, укладка.',
        book: 'Жазылу'
      }
    }
  }
})

export function useI18n() {
  const locale = computed(() => state.locale)

  const setLocale = (next) => {
    if (!state.messages[next]) return
    state.locale = next
    localStorage.setItem('locale', next)
  }

  const t = (path) => {
    const parts = path.split('.')
    let current = state.messages[state.locale]
    for (const key of parts) {
      if (current && Object.prototype.hasOwnProperty.call(current, key)) {
        current = current[key]
      } else {
        return path
      }
    }
    return current
  }

  return { locale, t, setLocale }
}

