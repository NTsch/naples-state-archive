xquery version "3.1";
declare namespace atom = "http://www.w3.org/2005/Atom";
declare namespace cei = "http://www.monasterium.net/NS/cei";

(: img dir must match fond name :)

for $charter in collection('/db/mom-data/metadata.charter.import/IT-ASNA')/atom:entry
for $fig in $charter//cei:figure
let $old-url := normalize-space($fig/cei:graphic/@url/data())
return if (contains($old-url, 'jpg') and not(contains($old-url, 'images.monasterium.net'))) then 
    let $fond := substring-before(substring-after($charter/atom:id/text(), 'IT-ASNA/'), '/')
    let $new-url := concat('https://images.monasterium.net/img/IT-ASNA/', $fond, '/', $old-url)
    return update replace $fig/cei:graphic with <cei:graphic url="{$new-url}"/>
else if (contains($old-url, 'jpg') and contains($old-url, 'images.monasterium.net')) then ()
else (
let $delete := ''
return update delete $fig
)
