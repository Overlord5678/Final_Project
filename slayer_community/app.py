from flask import Flask,render_template,request
app=Flask(__name__)
PER_PAGE=6
characters=[
    {
        "id":1,
        "name":"Танджиро Камадо",
        "faction":"Истребители демонов",
        "story":(
            "Главный герой,который стал охотником на демонов, "
            "чтобы найти способ превратить сестру обратно в человека"
        ),
        "image":"tanjiro.jpg",
        "audio":"tanjiro.mp3"
    },
    {
        "id":2,
        "name":"Нэзуко Камадо",
        "faction":"Демоны(союзники)",
        "story":(
            "Сестра Танджиро,превратившаяся в демона, "
            "а также сохранившая человеческие чувства"
        ),
        "image":"nezuko.jpg",
        "audio":"nezuko.mp3"
    },
    {
        "id":3,
        "name":"Дзеницу Агацума",
        "faction":"Истребители демонов",
        "story":(
            "Трусливый,но невероятно талантливый мечник, "
            "владеющий техникой грома.Всегда боится,а в критический момент показывает чудеса"
        ),
        "image":"zenitsu.jpg",
        "audio":"zenitsu.mp3"
    },
    {
        "id":4,
        "name":"Иноске Хасибира",
        "faction":"Истребители демонов",
        "story":(
            "Дикий воин,воспитанный кабанами. "
            "Сражается двумя мечами и обладает не человеческой выносливостью"
        ),
        "image":"inosuke.jpg",
        "audio":"inosuke.mp3"
    },
    {
        "id":5,
        "name":"Гию Томиока",
        "faction":"Истребители демонов(Столп воды)",
        "story":(
            "Молчаливый и серьёзный столп, "
            "который первым заметил потенциал Танджиро.Всегда действует хладнокровно"
        ),
        "image":"giyu.jpg",
        "audio":"giyu.mp3"
    },
    {
        "id":6,
        "name":"Шинобу Кочо",
        "faction":"Истребители демонов(Столп насекомого)",
        "story":(
            "Улыбчивая и острая на язык. "
            "Использует яды вместо прямых ударов мечом"
        ),
        "image":"shinobu.jpg",
        "audio":"shinobu.mp3"
    },
    {
        "id":7,
        "name":"Кёнджуро Ренгоку",
        "faction":"Истребители демонов(Столп пламени)",
        "story":(
            "Пылкий и благородный столп пламени, "
            "всегда готовый защитить слабых.Его девиз-гори ярко!"
        ),
        "image":"rengoku.jpg",
        "audio":"rengoku.mp3"
    },
    {
        "id":8,
        "name":"Митцури Канродзи",
        "faction":"Истребители демонов(Столп любви)",
        "story":(
            "Эмоциональная и сильная, "
            "владеющая гибким мечом,похожим на кнут.Очень добрая и заботливая"
        ),
        "image":"mitsuri.jpg",
        "audio":"mitsuri.mp3"
    },
    {
        "id":9,
        "name":"Обанай Игуро",
        "faction":"Истребители демонов(Столп змеи)",
        "story":(
            "Суровый и молчаливый, "
            "скрывающий лицо повязкой.Его меч извивается,как змея"
        ),
        "image":"obanai.jpg",
        "audio":"obanai.mp3"
    },
    {
        "id":10,
        "name":"Муичиро Токито",
        "faction":"Истребители демонов(Столп тумана)",
        "story":(
            "Гениальный мечник с фотографичной памятью,потомок рода Кокушибо. "
            "Эмоционально холоден,но внутри довольно добр"
        ),
        "image":"muichiro.jpg",
        "audio":"muichiro.mp3"
    },
    {
        "id":11,
        "name":"Гёмей Химэдзима",
        "faction":"Истребители демонов(Столп камня)",
        "story":(
            "Самый сильный,но-слепой, "
            "чувствующий всё вокруг через звук и вибрацию"
        ),
        "image":"gyomei.jpg",
        "audio":"gyomei.mp3"
    },
    {
        "id":12,
        "name":"Санеми Шиндзугава",
        "faction":"Истребители демонов(Столп ветра)",
        "story":(
            "Грубый и резкий,ненавидящий демонов всей душой. "
            "Его тело покрыто шрамами от прошлых боёв"
        ),
        "image":"sanemi.jpg",
        "audio":"sanemi.mp3"
    }
]

def paginate_list( data,page,per_page=PER_PAGE ):
    start=( page-1 )*per_page
    end=start+per_page
    return data[start:end]

@app.route('/')
def index():
    page=request.args.get( 'page',1,type=int )
    total_items=len(characters)
    page_items=paginate_list( characters,page,PER_PAGE )
    total_pages=( total_items+PER_PAGE-1 )//PER_PAGE

    return render_template(
        'index.html',
        characters=page_items,
        page=page,
        total_pages=total_pages
    )

if __name__=='__main__':
    app.run(debug=True)