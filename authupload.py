#-*- coding:utf-8 -*-
__author__ = 'chenming'

#from flickrauth import FlickrAU
from googleauth import GoogleAU
from vimeoauth import VimeoAU
from facebookauth import FacebookAU
#from instagramauth import InstagramAU

def CreateAuInstance(site):
    print(site)

    if site == 'facebook':
        return FacebookAU()
    elif site == 'youtube':
        return GoogleAU()
    elif site == 'vimeo':
        return VimeoAU()
    #elif site == 'flickr':
    #    return FlickrAU()
    # elif site == 'instagram':
    #     return InstagramAU()
    else:
        return None

if __name__ == '__main__':
    pass
    #au = CreateAuInstance('youtube')
    #au.SetBrand('wondershare')
    #print(au.GetLoginURL())
    #c = input('input :')
    #au.VerifyRedirectURL(c)
    #print(au.GetUserName())
    #at = au.GetAccessToken()
    #au.SetAccessToken(at)
    #au.StartUpload(r'C:\Users\ws\Desktop\社交分享\pysocialnetwork\1.mp4', '123456','Created with Wondershare Filmora', 'private', 'Film & Animation')
    #au.Wait()