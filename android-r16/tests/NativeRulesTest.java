package org.psalmprax.bibleinmotion;
/** Runs no Android services: limits only pure export filename/type checks. */
final class NativeRulesTest {
  static int checks=0;
  static void check(boolean b,String message){checks++;if(!b)throw new AssertionError(message);}
  public static void main(String[] args){
    for(String n:new String[]{"bible-in-motion-backup.json","gen-1-1.jpg","Genesis-Creation.mp4","voice-en-gen.bimvoice","Clip.webm"})check(ExportProvider.validName(n),n);
    for(String n:new String[]{"../secret","a/secret.json","a\\secret.json",".x","a..b.json","/root/x","a%2fother.json","a\n.json","","aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"})check(!ExportProvider.validName(n),n);
    check(!ExportProvider.validName(null),"null");
    check("application/json".equals(ExportProvider.mime("backup.json")),"JSON");
    check("image/jpeg".equals(ExportProvider.mime("verse.jpg")),"JPEG");
    check("video/mp4".equals(ExportProvider.mime("clip.mp4")),"MP4");
    check("video/webm".equals(ExportProvider.mime("clip.webm")),"WebM");
    check("application/octet-stream".equals(ExportProvider.mime("voice.bimvoice")),"voice");
    System.out.println("PASS: "+checks+" pure path and MIME checks (not Android service tests)");
  }
}
