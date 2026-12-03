#include <stdlib.h>
char    **ft_split(char *s)
{
    int i = 0;
    int j = 0;
    int k;
    char **a = malloc(9999);
    while(s[i])
    {
        k = 0;
        a[j] = malloc(9999);
        while(s[i] == ' ' || s[i] == '\n' || s[i] == '\t')
            i++;
        if(!s[i])
            break;
        while(s[i] != ' ' && s[i] != '\t' && s[i] != '\n' && s[i])
            a[j][k++] = s[i++];
        a[j++][k] = '\0';
    }
    a[j] = NULL;
    return(a);
}