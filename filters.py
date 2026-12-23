#this library works well with PIL module
#this library contains operations for individual pixel and multiple pixels operations
def normalize_channel(c):
    if not type(c) is type(3):
        return False
    if c<0:
        c=256-c
    c%=256
    return c
def normalize_rgb(r,g,b):
    return (normalize_channel(r),normalize_channel(g),normalize_channel(b)) 

def validate_size(width,height):
    is_valid=(type(width) is type(3) and type(height) is type(3)) and width>=0 and height>=0
    return is_valid

def complement_filter(r,g,b):
    (r,g,b)=normalize_rgb(r,g,b)
    (r,g,b)=(255-r,255-g,255-b)
    if r is False or g is False or b is False:
        return False
    return (r,g,b)

def contrast(r,g,b,increase_factor=1.25,decrease_factor=0.75):
    (r,g,b)=normalize_rgb(r,g,b)
    if (r and g and b) is False:
        return False
    mid_ch=255//2
    if r<=mid_ch:
        r*=decrease_factor
    else:
        r*=increase_factor
    if g<=mid_ch:
        g*=decrease_factor
    else:
        g*=increase_factor
    if b<=mid_ch:
        b*=decrease_factor
    else:
        b*=increase_factor
    (r,g,b)=(int(r)%256,int(g)%256,int(b)%256)
    return (r,g,b)

def black(r,g,b):
    return (0,0,0)
def white(r,g,b):
    return (255,255,255)

def grey(r,g,b):
    (r,g,b)=normalize_rgb(r,g,b)
    if r is False or g is False or b is False:
        return False
    c=(r+g+b)//3
    return (c,c,c)

def contour(r,g,b):
    (r,g,b)=normalize_rgb(r,g,b)
    if r is False or g is False or b is False:
        return False
    avg=256//2
    if r+g+b<avg*3:
        return (0,0,0)
    return (r,g,b)

def three_colors(r,g,b,ch1=(255,0,0),ch2=(0,255,0),ch3=(0,0,255)):
    (r,g,b)=normalize_rgb(r,g,b)
    if r is False or g is False or b is False:
        return False
    max_ch=max([r,g,b])
    if max_ch==r:
        return ch1 #rgb for pure red
    elif max_ch==g:
        return ch2 #rgb for pure green
    elif max_ch==b:
        return ch3 #rgb for pure blue
    else:
        random_ch=[ch1,ch2,ch3].random()
        return random_ch
def to_rgb(r,g,b):
    return three_colors(r,g,b)
def romanian_flag(r,g,b):
    return three_colors(r,g,b,(255,255,0),(255,0,0),(0,0,255))

def two_colors(r,g,b,ch1=(0,0,0),ch2=(255,255,255)):
    (r,g,b)=normalize_rgb(r,g,b)
    if r is False or g is False or b is False:
        return False
    if (r+g+b)//3 <= 255//2 :
        return ch1
    else:
        return ch2
def black_and_white(r,g,b):
    return two_colors(r,g,b)
def black_and_yellow(r,g,b):
    return two_colors(r,g,b,(0,0,0),(255,255,0))
def royal(r,g,b):
    return two_colors(r,g,b,(128,0,128),(255,255,0))
def blue_and_white(r,g,b):
    return two_colors(r,g,b,(255,255,255),(0,0,255))

#below is not really a filter, but a helper function
def pixels_avg(pixels):
    r_sum=0
    g_sum=0
    b_sum=0
    n=len(pixels)
    for pixel in pixels:
        r_sum+=pixel[0]
        g_sum+=pixel[1]
        b_sum+=pixel[2]
    return (r_sum//n,g_sum//n,b_sum//n)

def blur(pixels,width,height,blur_factor=2):
    if not validate_size(width,height):
        return False
    for x in range(0,width,3):
        for y in range(0,height,3):
            local_pixels=[]
            local_coords=[]
            for close_x in range(x-blur_factor,x+blur_factor+1):
                if close_x<0 or close_x>=width:
                    continue
                for close_y in range(y-blur_factor,y+blur_factor+1):
                    if close_y<0 or close_y>=height:
                        continue
                    local_pixels.append(pixels[close_x,close_y])
                    local_coords.append((close_x,close_y))
            pix_avg=pixels_avg(local_pixels)
            for coord in local_coords:
                (close_x,close_y)=coord
                pixels[close_x,close_y]=pix_avg
    return True

def zoom(pixels,width,height,zoom_factor=2):
    if not validate_size(width,height) or zoom_factor<=0 or type(zoom_factor) is not type(3):
        return False
    new_height=zoom_factor*height
    new_width=zoom_factor*width
    pixels2=[[pixels[col//zoom_factor,row//zoom_factor] for col in range(new_width)] for row in range(new_height)]
    return pixels2

def shrink(pixels,width,height,shrink_factor=2):
    if not validate_size(width,height) or shrink_factor <=0 or type(shrink_factor) is not type(3):
        return False
    new_height=height//shrink_factor
    new_width=width//shrink_factor
    pixels2=[[pixels[col*shrink_factor,row*shrink_factor] for col in range(new_width)] for row in range(new_height)]
    return pixels2

