from django.contrib.auth.models import User
from NewsPortal.models import Author, Category, Post, PostCategory, Comment

# 1. Создать двух пользователей
user1 = User.objects.create_user(username='ivan', password='password123')
user2 = User.objects.create_user(username='maria', password='password123')

# 2. Создать два объекта модели Author, связанные с пользователями
author1 = Author.objects.create(user=user1, rating=0)
author2 = Author.objects.create(user=user2, rating=0)

# 3. Добавить 4 категории в модель Category
cat_sport = Category.objects.create(name='Спорт')
cat_politics = Category.objects.create(name='Политика')
cat_education = Category.objects.create(name='Образование')
cat_tech = Category.objects.create(name='Технологии')

# 4. Добавить 2 статьи и 1 новость
post_article1 = Post.objects.create(
    author=author1,
    type=Post.ARTICLE,
    title='Как начать бегать: советы для новичков',
    text='Бег — это отличный способ поддерживать здоровье и форму. В этой статье мы расскажем, как правильно начать бегать, чтобы не навредить себе и получать удовольствие от процесса. Важно подобрать правильную обувь, следить за техникой и постепенно увеличивать нагрузку. Не забывайте про разминку и заминку, а также про достаточное количество воды во время тренировок. Регулярные пробежки помогут укрепить сердечно-сосудистую систему, улучшить настроение и повысить выносливость. Начните с небольших дистанций и постепенно увеличивайте их, прислушиваясь к своему организму.',
    rating=0
)

post_article2 = Post.objects.create(
    author=author1,
    type=Post.ARTICLE,
    title='Основы программирования на Python',
    text='Python — один из самых популярных языков программирования в мире. Он прост в изучении и широко используется в различных областях: от веб-разработки до анализа данных и машинного обучения. В этой статье мы рассмотрим основы синтаксиса Python, основные типы данных, условные операторы и циклы. Вы узнаете, как работать со списками, словарями и множествами, а также как писать простые функции. Python идеально подходит для начинающих программистов благодаря своей читаемости и обширной документации. Мы также рассмотрим несколько примеров кода, которые помогут вам лучше понять, как работает язык.',
    rating=0
)

post_news1 = Post.objects.create(
    author=author2,
    type=Post.NEWS,
    title='Новый рекорд в марафоне установлен на чемпионате мира',
    text='На чемпионате мира по лёгкой атлетике был установлен новый мировой рекорд в марафоне. Спортсмен из Кении преодолел дистанцию в 42,195 км за 2 часа 1 минуту и 9 секунд, побив предыдущий рекорд на 16 секунд. Этот результат стал настоящим прорывом в мире лёгкой атлетики и вызвал восторг у болельщиков по всему миру. Эксперты отмечают, что такой результат стал возможен благодаря новым тренировочным методикам и улучшению экипировки спортсменов. Рекорд был зафиксирован официальными судьями и уже внесён в Книгу рекордов Гиннесса.',
    rating=0
)

# 5. Присвоить категории (как минимум в одном посте должно быть не меньше 2 категорий)
PostCategory.objects.create(post=post_article1, category=cat_sport)
PostCategory.objects.create(post=post_article1, category=cat_education)  # 2 категории

PostCategory.objects.create(post=post_article2, category=cat_tech)
PostCategory.objects.create(post=post_news1, category=cat_sport)

# 6. Создать как минимум 4 комментария к разным объектам модели Post
comment1 = Comment.objects.create(
    post=post_article1,
    user=user2,
    text='Отличная статья! Очень полезные советы для начинающих бегунов.'
)

comment2 = Comment.objects.create(
    post=post_article2,
    user=user1,
    text='Спасибо за статью! Python действительно очень понятный язык.'
)

comment3 = Comment.objects.create(
    post=post_news1,
    user=user1,
    text='Впечатляющий результат! Спортсмен показал невероятную выносливость.'
)

comment4 = Comment.objects.create(
    post=post_article1,
    user=user1,
    text='Согласен с автором, разминка и заминка — это очень важно.'
)

# 7. Применяя функции like() и dislike() к статьям/новостям и комментариям, скорректировать рейтинги
post_article1.like()
post_article1.like()
post_article1.like()
post_article1.dislike()

post_article2.like()
post_article2.like()

post_news1.like()
post_news1.like()
post_news1.like()
post_news1.like()
post_news1.dislike()

comment1.like()
comment1.like()
comment1.like()

comment2.like()
comment2.dislike()

comment3.like()

comment4.like()
comment4.like()
comment4.like()
comment4.like()

# 8. Обновить рейтинги пользователей
author1.update_rating()
author2.update_rating()

# 9. Вывести username и рейтинг лучшего пользователя
best_author = Author.objects.order_by('-rating').first()
print(f'Лучший пользователь: {best_author.user.username}, рейтинг: {best_author.rating}')

# 10. Вывести дату добавления, username автора, рейтинг, заголовок и превью лучшей статьи
best_post = Post.objects.order_by('-rating').first()
print(
    f'Дата: {best_post.created_at}, '
    f'Автор: {best_post.author.user.username}, '
    f'Рейтинг: {best_post.rating}, '
    f'Заголовок: {best_post.title}, '
    f'Превью: {best_post.preview()}'
)

# 11. Вывести все комментарии (дата, пользователь, рейтинг, текст) к этой статье
comments_to_best_post = Comment.objects.filter(post=best_post).order_by('created_at')
for c in comments_to_best_post:
    print(f'Дата: {c.created_at}, Пользователь: {c.user.username}, Рейтинг: {c.rating}, Текст: {c.text}')
