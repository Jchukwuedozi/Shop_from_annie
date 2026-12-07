from django.db import models

class ProductCategoryType(models.TextChoices):
    clothes = 'cl', 'cothes'
    shoe = 'sh', 'shoes'
    bag = 'bg', 'bags'

class ColourType(models.TextChoices):
    Red = 'R', 'Red'
    Yellow = 'Y', 'Yellow'
    Green = 'G', 'Green' 
    Blue = 'B', 'Blue'  
    White = 'W', 'White'
    Black = 'Bk', 'Black'
    Grey = 'Gy', 'Grey'
    Purple = 'P', 'Purple'

class WearsType(models.TextChoices):
    gowns = 'gown', 'gown'
    tshirts = 't-shirt', 't-shirt'
    trousers = 'trousers', 'trousers'
    shorts = 'shorts', 'shorts'
    skirts = 'skirts', 'skirts'
    underwears = 'underwears', 'underwears'

class GenderType(models.TextChoices):
    male = 'M', 'male'
    female = 'F', 'female'

class WearsSize(models.TextChoices):
    XS = 'XS', 'Xsmall'
    S = 'S', 'small'
    M = 'M', 'medium'
    L = 'L', 'large'
    XL = 'XL', 'Xlarge'
    XXL = 'XXL', 'XXlarge'
    XXXL = 'XXXL', 'XXXLarge'

class FootwearType(models.TextChoices):
    Corporate = 'Corp', 'Corporate'
    Sneakers = 'Sneakers', 'Sneakers'
    Loafers = 'Loafers', 'Loafers'
    Pams = 'Pams', 'Pams'

class ShoeSize(models.TextChoices):
    S36 = 'S36', 'S36'
    S37 = 'S37', 'S37'
    S38 = 'S38', 'S38'
    S39 = 'S39', 'S39'
    S40 = 'S40', 'S40'
    S41 = 'S41', 'S41'
    S42 = 'S42', 'S42'
    S44 = 'S44', 'S44'

class BagType(models.TextChoices):
    HB = 'HB', 'Hand bag'
    OB = 'OB', 'One hand bag'
    BP = 'BP', 'Bag pack'

class BagSize(models.TextChoices):
    PB = 'PB', 'purse'
    SB = 'SB', 'small bag'
    MB = 'MB', 'medium bag'
    LB = 'LB', 'large bag'



