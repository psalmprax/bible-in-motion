package org.psalmprax.bibleinmotion;
import java.io.*;
final class ByteRangeTest {
 static int n=0;
 static void check(boolean b,String m){n++;if(!b)throw new AssertionError(m);}
 static void test(String raw,long size,long start,long end){ByteRange a=ByteRange.parse(raw,size);check(a.start==start&&a.end==end,raw);check(a.length()==end-start+1&&a.contentRange().equals("bytes "+start+"-"+end+"/"+size),"headers");}
 static void bad(String s,long size){try{ByteRange.parse(s,size);throw new AssertionError("invalid accepted: "+s);}catch(IllegalArgumentException e){n++;}}
 public static void main(String[] args)throws Exception{
    test("bytes=0-9",100,0,9);test("bytes=95-",100,95,99);test("bytes=-10",100,90,99);test("bytes=95-500",100,95,99);test("bytes=-999",100,0,99);test("bytes=0-0",1,0,0);
    for(String s:new String[]{"bytes=-0","bytes=100-","bytes=10-4","bytes=0-5,10-12","units=1-2","bytes=+1-","bytes=1-2\nheader","bytes=999999999999999999999999-","bytes=-","bytes="})bad(s,100);
    bad(null,100);bad("bytes=0-",0);
    byte[] src={0,1,2,3,4,5,6};ByteArrayInputStream b=new ByteArrayInputStream(src);
    ByteRange.skipFully(b,2);InputStream r=ByteRange.limited(b,3);byte[] dest=new byte[9];check(r.read(dest)==3,"bounded read");
    check(dest[0]==2&&dest[2]==4&&r.read()==-1,"no overread");check(b.read()==5,"underlying offset preserved");
    InputStream r2=ByteRange.limited(new ByteArrayInputStream(src),2);check(r2.skip(999)==2&&r2.read()==-1,"bounded skip");
    try{ByteRange.skipFully(new ByteArrayInputStream(src),100);throw new AssertionError("short skip accepted");}catch(EOFException e){n++;}
    System.out.println("PASS "+n+" native media Range/offset/limited-stream checks (pure JVM)");
 }
}
