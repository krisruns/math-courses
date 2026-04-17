content = """/*-- scss:defaults --*/

$module-blue:   #1e508c;
$concept-gray:  #3c3c3c;
$rule-gray:     #b4b4b4;
$tag-bg:        #ebf3fc;
$tag-border:    #8cb9e6;
$dc-blue:       #195aaa;
$ab-green:      #22823c;
$bc-orange:     #be640a;
$ext-red:       #a02828;

/*-- scss:rules --*/

body {
  font-family: Georgia, serif;
  color: $concept-gray;
}

h2 {
  color: $module-blue;
  font-weight: 700;
  border-bottom: 2px solid $rule-gray;
  padding-bottom: 4px;
  margin-top: 2rem;
}

h3 {
  color: $concept-gray;
  font-weight: 600;
}

.tag-dc, .tag-ab, .tag-bc, .tag-ext {
  display: inline-block;
  font-size: 0.62rem;
  font-weight: 700;
  padding: 1px 5px;
  border-radius: 3px;
  vertical-align: middle;
  line-height: 1.6;
}

.tag-dc {
  background-color: #d6e4f7;
  color: $dc-blue;
  border: 1px solid #a8c4e8;
}

.tag-ab {
  background-color: #d4edda;
  color: $ab-green;
  border: 1px solid #a3d4ae;
}

.tag-bc {
  background-color: #fdebd0;
  color: $bc-orange;
  border: 1px solid   border: 1px solid   border:gr  border: 1px solid   bordor: $ext-red  border: 1px sosolid #e0  border: 1px solid   b
  background-color: $tag-b  background-color: $lid   background-color: $-lef  background-color: $taue;
  border-radius: 4px;
  padding: 0.6rem 0.9rem;
  padding: 0.6rem 0.9.5rem  padding: 0.6remd {
  font-w  font-w  font-w  font-w  fo-bl  font-w  font-w  f 0.4rem;
}

......................: right;
  font-size:   font-size:olor: #888;
  font-style: i  font-style: i  font
  list-style: none;
  padding  padding  padding  pa-t  padding  paddinbj-lis  padding  padding  padding  papadding-left: 1em;
  margin-bott  margin-bott  margieight: 1.55;
}

.obj-list li::before {
  content: "\\2022";
  color: $module-blue;
  position: absolute;
  left: 0;
  font-weight: 700;
}

.legend-box {
  background: #f7f7f7;
  border: 1px solid #ccc;
  border-ra  border-ra  bording: 0.75rem 1rem;
  margin-bott  margin-bott  margin-bo 0.88rem;
}

@medi@medi@medi@medi@medi@menavbar, .toc { display: none !important; }
  body { font-size: 11pt; }
}
"""

with open('assets/styles.scss', 'w') as f:
    f.write(content)
print("Done — assets/styles.scss written successfully")
