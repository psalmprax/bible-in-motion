package org.psalmprax.bibleinmotion;

import java.io.*;

/** Single, bounded HTTP byte range for bundled media assets only. */
final class ByteRange {
    final long start,end,total;
    private ByteRange(long s,long e,long t){start=s;end=e;total=t;}
    long length(){return end-start+1;}
    String contentRange(){return "bytes "+start+"-"+end+"/"+total;}
    static ByteRange parse(String raw,long total){
        if(total<=0||raw==null||raw.length()>96)throw new IllegalArgumentException("Invalid range");
        String v=raw.trim();
        if(!v.matches("bytes=(?:[0-9]+-[0-9]*|-[0-9]+)"))throw new IllegalArgumentException("Expected single byte range");
        String r=v.substring(6);int dash=r.indexOf('-');
        String a=r.substring(0,dash),b=r.substring(dash+1);
        try{
            if(a.isEmpty()){
                long suffix=Long.parseLong(b);if(suffix<=0)throw new IllegalArgumentException("Invalid suffix");
                return new ByteRange(Math.max(0,total-Math.min(total,suffix)),total-1,total);
            }
            long start=Long.parseLong(a),end=b.isEmpty()?total-1:Math.min(total-1,Long.parseLong(b));
            if(start<0||start>=total||end<start)throw new IllegalArgumentException("Unsatisfiable range");
            return new ByteRange(start,end,total);
        }catch(NumberFormatException e){throw new IllegalArgumentException("Invalid range",e);}
    }
    static void skipFully(InputStream in,long n)throws IOException{
        while(n>0){long x=in.skip(n);if(x>0)n-=x;else if(in.read()==-1)throw new EOFException("Asset shorter than byte range");else n--;}
    }
    static InputStream limited(InputStream in,long length){
        if(length<0)throw new IllegalArgumentException("Invalid byte length");
        return new FilterInputStream(in){
            long remaining=length;
            @Override public int read()throws IOException{if(remaining<=0)return -1;int x=super.read();if(x>=0)remaining--;return x;}
            @Override public int read(byte[] b,int off,int len)throws IOException{
                if(len==0)return 0;if(remaining<=0)return -1;
                int n=super.read(b,off,(int)Math.min(remaining,len));if(n>0)remaining-=n;return n;
            }
            @Override public long skip(long n)throws IOException{long x=super.skip(Math.max(0,Math.min(n,remaining)));remaining-=x;return x;}
            @Override public int available()throws IOException{return (int)Math.min(remaining,super.available());}
            @Override public boolean markSupported(){return false;}
            @Override public synchronized void mark(int n){}
            @Override public synchronized void reset()throws IOException{throw new IOException("mark/reset not supported");}
        };
    }
}
