import json
from instapy import InstaPy
from instapy import smart_run
from instapy import set_workspace


########## SETTINGS ##########
##############################
########## INSTABOT ##########
igUsername = None
igPassword = None
hashtags = None
likeAmmount = None
followAmmount = None
unfollowAmmount = None
toFollowFollowersAccounts = None
########## INSTABOT ##########
########## FUNCTIONS ##########
########## FUNCTIONS ##########
followByTags = None
likeByTags = None
followUserFollowers = None
unfollowUsers = None
unfollowInstaBotFollow = None
########## FUNCTIONS ##########
##############################
########## SETTINGS ##########

def settingsLoader():
    global igUsername
    global igPassword
    global hashtags
    global likeAmmount
    global followAmmount
    global unfollowAmmount
    global toFollowFollowersAccounts
    global followByTags
    global likeByTags
    global followUserFollowers
    global unfollowUsers
    global unfollowInstaBotFollow
    ##############################
    ##############################
    with open("settings.json","r") as f:
        settings = json.load(f)
    ########## INSTABOT ##########
    igUsername = settings['instaBot'][0]['igUsername']
    igPassword = settings['instaBot'][0]['igPassword']
    hashtags = settings['instaBot'][0]['hashtags']
    likeAmmount = settings['instaBot'][0]['likeAmmount']
    followAmmount = settings['instaBot'][0]['followAmmount']
    unfollowAmmount = settings['instaBot'][0]['unfollowAmmount']
    toFollowFollowersAccounts = settings['instaBot'][0]['toFollowFollowersAccounts']
    ########## INSTABOT ##########
    ########## FUNCTIONS ##########
    followByTags = settings['functions'][0]['followByTags']
    likeByTags = settings['functions'][0]['likeByTags']
    followUserFollowers = settings['functions'][0]['followUserFollowers']
    unfollowUsers = settings['functions'][0]['unfollowUsers']
    unfollowInstaBotFollow =settings['functions'][0]['unfollowInstaBotFollow']
    ########## FUNCTIONS ##########

def main():
    ########## INIT ##########
    set_workspace(path="workspace/")
    session = InstaPy(username=igUsername, password=igPassword,
    headless_browser=False)
    ########## INIT ##########

    with smart_run(session):
        ########## OUTPUT ##########
        print("#"*35)
        print(f"IGUsername:                [{igUsername}]")
        print("IGPassword:                 [*****]")
        print(f"Hashtags:                  {hashtags}")
        print(f"LikeAmmount:               [{likeAmmount}]")
        print(f"FollowAmmount:             [{followAmmount}]")
        print(f"UnfollowAmmount:           [{unfollowAmmount}]")
        print(f"Follow someone else's followers(accounts): [{toFollowFollowersAccounts}]")
        print("#"*35)
        print(f"FollowByTags:              [{followByTags.upper()}]")
        print(f"LikeByTags:                [{likeByTags.upper()}]")
        print(f"FollowUserFollowers:       [{followUserFollowers.upper()}]")
        print(f"UnfollowUsers:             [{unfollowUsers.upper()}]")
        print(f"UnfollowInstaBotFollow:    [{unfollowInstaBotFollow.upper()}]")
        print("#"*35)
        ########## OUTPUT ##########

        ########## SET ##########
        session.set_smart_hashtags(hashtags, sort='top')
        session.set_user_interact(amount=3, randomize=True, percentage=100, media='Photo')
        ########## SET ##########

        ########## ACTIONS ##########
        if followByTags == "True":
            session.follow_by_tags(hashtags, amount=followAmmount, use_smart_hashtags=True)
        if likeByTags == "True":
            session.like_by_tags(hashtags, amount=likeAmmount, interact=True, use_smart_hashtags=True)
        if followUserFollowers == "True":
            session.follow_user_followers(toFollowFollowersAccounts, amount=followAmmount, randomize=False)
        ########## CLOSING ACTIONS ##########
        if unfollowUsers == "True":
            session.unfollow_users(amount=unfollowAmmount, allFollowing=True, style="RANDOM")
        if unfollowInstaBotFollow == "True":
            session.unfollow_users(amount=unfollowAmmount, InstapyFollowed=(True, "all"), style="FIFO")

if __name__ == "__main__":
    settingsLoader()
    main()
