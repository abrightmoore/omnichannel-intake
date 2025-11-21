# @TheWorldFoundry
import os
import shutil
import pygame

img_key = pygame.image.load("_keyart.png")       #   Pre-rendered. Use/scale this one if the ratios are ok
img_keynologo = pygame.image.load("_keynotitle.png")
img_bg = pygame.image.load("_background.png")    #   This should be bigger than the required asset
img_title = pygame.image.load("_title.png")      #   This can be scaled to size and placement
img_hero = pygame.image.load("_hero.png")        #   This can be scaled to suit size and placement

sizes = [
    [160,600,"xboxchanneltoolkitbanner","jpeg"],
    [1080,1920,"xboxchanneltoolkitsocial","jpeg"],
    [1080,1920,"appleinappevent","png",False],
    [1080,1920,"social","png"],
    [1000,1500,"xboxchanneltoolkitsocial","jpeg"],
    [1080,1350,"xboxchanneltoolkitsocial","jpeg"],
    [1080,1350,"nintendosocial","png"],
    [694,758,"xboxgamepass","jpg",False],
    [1080,1080,"xboxchanneltoolkitsocial","jpeg"],
    [640,640,"xboxnewsletters","png"],
    [1080,1080,"googleplaystore","png"],
    [1080,1080,"dotnethomepage","jpg",False],
    [277,277,"dotnetblogeditorial","png"],
    [565,565,"dotnetblogeditorial","png"],
    [1080,1080,"nintendosocial","png"],
    [1080,1080,"social","png"],
    [1800,1080,"dotnethomepage","jpg",False],
    [1280,768,"dotnetblogeditorial","png"],
    [864,505,"dotnetblogeditorial","png"],
    [490,276,"nintendoswitchnews","jpeg"],
    [860,484,"xboxdasheditorial","jpg",False],
    [860,484,"xboxgamepass","jpg",False],
    [1920,1080,"xboxchanneltoolkitsocial","jpeg"],
    [1920,1080,"xboxnewsletters","png"],
    [1920,1080,"xboxdasheditorial","jpg",False],
    [1920,1080,"xboxapponpc","png",False],
    [1920,1080,"googleplaystore","png",False],
    [1920,1080,"appleinappevent","png",False],
    [3840,2160,"playstationnews","jpeg",False],
    [1920,1080,"dotnethomepage","jpg",False],
    [1280,720,"dotnetblogeditorial","jpeg"],
    [1920,1080,"xboxgamepass","jpg",False],
    [800,450,"nintendoswitchnews","jpeg"],
    [1184,666,"nintendoswitchnews","jpeg"],
    [1920,1080,"xboxcom","png",False],
    [1920,1080,"social","png"],
    [1920,1080,"xboxclub","png"],
    [1920,1080,"whatsapp","png"],
    [1920,1080,"discord","png"],
    [1083,609,"xboxcom","png",False],
    [1068,600,"xboxgamepass","jpg",False],
    [358,201,"nintendoswitchnews","jpeg"],
    [428,240,"xboxdasheditorial","jpg",False],
    [428,240,"xboxgamepass","jpg",False],
    [380,212,"xboxdasheditorial","jpg",False],
    [1200,630,"xboxchanneltoolkitsocial","jpeg"],
    [1140,565,"dotnetblogeditorial","jpeg"],
    [565,277,"dotnetblogeditorial","jpeg"],
    [1920,860,"xboxchanneltoolkitbanner","jpeg"],
    [220,97,"dotnethomepage","jpg",False],
    [1170,500,"dotnetblogeditorial","jpeg"],
    [1600,675,"xboxcom","png",False],
    [820,312,"socialbanners","png"],
    [1920,720,"amazonbillboardinsiderus","jpg"],
    [640,260,"amazonbillboardinsiderus_logo","png",True],
    [2560,932,"dotnethomepage","jpg",False],
    [1920,644,"xboxdasheditorial","jpg",False],
    [1500,500,"socialbanners","png"],
    [1724,484,"xboxdasheditorial","jpg",False],
    [1724,484,"xboxgamepass","jpg",False],
    [750,180,"xboxchanneltoolkitbanner","jpeg"],
    [1920,400,"xboxchanneltoolkitbanner","jpeg"],
    [728,90,"xboxchanneltoolkitbanner","jpeg"],
    [800,80,"xboxchanneltoolkitbanner","jpeg"]
]

for row in sizes: # Make each asset and save it to storage in an output folder
    width = row[0]
    height = row[1]
    folder = row[2]
    file_type = row[3]
    logo_flag = 1;
    if len(row) > 4:
        if row[4] == True:
            logo_flag = 2 # Only logo
        else:
            logo_flag = 0 # No logo
    
    name = folder+"_"+str(width)+"_"+str(height)+"."+file_type
    print("Processing "+name)
    # img = pygame.Surface([width,height],pygame.SRCALPHA);
    aspect = "Square"
    ratio = width/height
    # Clip the background, if possible, into the size needed
    # Otherwise scale it with distortion
    
    if(width > height):
        aspect = "Landscape"
    if(height > width):
        aspect = "Portrait"
    
    #   Check if the ratios support scaling original composition
    if(img_key.get_height()/(img_key.get_height()+img_key.get_width()) == height/(height + width) and 
        img_key.get_width()/(img_key.get_height()+img_key.get_width()) == width/(height + width)):
        
        if logo_flag == 1:
            img = pygame.transform.scale(img_key, [width, height])
        elif logo_flag == 0:
            img = pygame.transform.scale(img_keynologo, [width, height])
        elif logo_flag == 2:    # Only title, transparent background
            img = pygame.transform.scale(img_title, [width, height])
        pygame.image.save(img, name)
    
    else:
        print("Recomposing...")
        if logo_flag == 2:
            img = pygame.Surface([width, height], pygame.SRCALPHA);
        else:
            img = pygame.transform.scale(img_bg, [width, height]) # Naive scaling of the background

        # Place the text
        if logo_flag > 0:
            new_height = int(width/img_title.get_width() * img_title.get_height())       
            if(new_height <= img.get_height()):
                img_logo = pygame.transform.scale(img_title, [width, new_height])
                img.blit(img_logo, [(img.get_width()>>1)-(img_logo.get_width()>>1),
                            0])
            else:
                # There's very little room for the logo
                new_width = int(height/img_title.get_height() * width)
                new_height = height
                
                img_logo = pygame.transform.scale(img_title, [width, new_height])
                img.blit(img_logo, [(img.get_width()>>1)-(img_logo.get_width()>>1),
                            0])
       
       
       
        # Place the hero
        if logo_flag != 2:
            if(aspect == "Landscape"):
                hero_height = int(img.get_height()/1.5)
                hero_width = int(hero_height/img_hero.get_height() * img_hero.get_width())
                img_hero_final = pygame.transform.scale(img_hero, [hero_width, hero_height])
                
                if logo_flag > 0:
                    img.blit(img_hero_final, [(img.get_width()>>1)-(img_hero_final.get_width()>>1), 
                                            (img.get_height()>>1)-(img_hero_final.get_height()>>1)+(img_logo.get_height()>>2)])
                else:
                    img.blit(img_hero_final, [(img.get_width()>>1)-(img_hero_final.get_width()>>1), 
                                            (img.get_height()>>1)-(img_hero_final.get_height()>>1)])                
            if(aspect == "Portrait" or aspect == "Square"):
                hero_width = int(img.get_width()/1.3)
                hero_height = int(hero_width/img_hero.get_width() * img_hero.get_height())
                img_hero_final = pygame.transform.scale(img_hero, [hero_width, hero_height])
                
                img.blit(img_hero_final, [(img.get_width()>>1)-(img_hero_final.get_width()>>1), 
                                            (img.get_height()>>1)-(img_hero_final.get_height()>>1)])            
                
        pygame.image.save(img, name)
        
print("Complete.")