unsigned int    lcm(unsigned int a, unsigned int b)
{
    unsigned int x = a;
    unsigned int y = b;
    unsigned int rem;
    if(!a || !b)
        return(0);
    while(y)
    {
        rem = x % y;
        x = y;
        y = rem;
    }
    return(a * b / x);
}