from django.db import models

GENRES = (
    ('Комиксы','Комиксы'),
    ('Финансы','Финансы'),
    ('Классика','Классика')
)

class Book(models.Model):
    title = models.CharField(max_length=15,verbose_name='Название книгы')
    image = models.ImageField(upload_to='book/',verbose_name='Загрузите фото')
    image2 = models.ImageField(upload_to='book/',verbose_name='Загрузите фото')
    description = models.TextField(verbose_name='Укажите описание для книга', blank=True)
    genre = models.CharField(choices=GENRES,verbose_name='Выберите Жанр',default='Книга',max_length=15)
    audio_book = models.URLField(null=True,blank=True,verbose_name='Укажите ссылку для книгу')
    author = models.CharField(max_length=20,null=True)
    count_pages = models.IntegerField(null=True)
    created_data_book = models.DateField(verbose_name='Укажите дату создание книгу')
    created_at = models.DateField(auto_now_add=True)

    def __str__(self):
        return f'{self.title}-{self.genre}'
    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книгы'