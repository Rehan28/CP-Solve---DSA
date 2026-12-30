#include<bits/stdc++.h>
//Muku28
using namespace std;typedef long long ll;
void Muku28(){ios_base::sync_with_stdio(false);cin.tie(NULL);}
void printi(int x){cout<<x<<"\n";}void printl(ll x){cout<<x<<"\n";}
void prints(string x){cout<<x<<"\n";}
void show(int a[], int arraysize){for (int i = 0; i < arraysize; ++i){
cout << a[i] << ",";}}void dbg(int x) {cout << "x is " << x << endl; }
typedef vector<int> vi;typedef vector<string> vs;typedef pair<int, int> pii;
#define cinv(v,n) for(int i=0;i<n;i++){int a;cin>>a;v.push_back(a);}
#define cin(a,n) for(int i=0;i<n;i++){cin>>a[i];}
#define rep(i, a, b) for(int i = a; i < (b); ++i)
#define all(v) v.begin(),v.end()
#define nl cout<<"\n";
//Muku28
int main()
{
    Muku28();
     int t;
    cin>>t;
   while(t--)
    {
        int a[3];
        int b[3];
        rep(i,0,3)
        {
            cin>>a[i];
            b[i] = a[i];
        }
        sort(a,a+3);
        bool c = false;
        int x = a[2]+1;
        if(a[2]==a[0] || a[2]==a[1])
        {
            c = true;
        }
        if(c)
        {
            for(int i=0;i<3;i++)
            {
                cout<<(x-b[i])<<" ";
            }
            nl;
        }
        else
        {
            for(int i=0;i<3;i++)
            {
                if(b[i]==x-1)
                {
                    cout<<0<<" ";
                }
                else cout<<(x-b[i])<<" ";
                
            }
            nl;
        }
    }
  return 0;
 }