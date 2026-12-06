---
description: "Ark Passive, CPM and Bid calculators for Deathblade, Bible character import, bonus skill codes and useful links."
---

# Additional Resources

![313 sticker](assets/shared/sticker-313.png){: .page-sticker }

## Ark Passive Calculator

*Finds the optimal setup for your Deathblade and party composition.* [How it works](resources/calculator.md){ .calc-doc-link }

<div class="ap-calc">

<!-- Top bar: Build chips and preset slots on the left, Load Character and
     the file actions on the right. One instance for the whole calculator. Desktop (>900px):
     the whole bar is sticky under the site header (see .ap-calc-bar in
     extra.css). Mobile (<=900px): the toolbar scrolls with the page and
     only the Build pill (.ap-build-dock) is fixed to the bottom of the
     viewport, with a JS-driven release once the calculator scrolls out of
     view (updateDockStuckState in ark-passive-calculator.js).
     The Build chips are two tiers, Family (RE/Surge) plus the active
     family's Variant chips (2 for RE because 111 and 313 are
     computationally identical and share one "111/313" chip, 3 for Surge;
     see BRACE_SPEC_BUILDS and normalizeBraceSpecBuild in the JS). Only one
     Variant tier is shown at a time, the other is hidden by
     syncBuildToggleUI. They write to the real ap-brace-spec-build <select>
     further down. Real chip buttons rather than a <select> because every
     option has to stay visible at once. -->
<div class="ap-calc-bar">
<div class="ap-build-dock">
  <button type="button" class="ap-build-dock-trigger" aria-haspopup="true" aria-expanded="false">
    <span class="ap-build-dock-trigger-label">Build</span>
    <span class="ap-build-dock-trigger-chevron" aria-hidden="true">&#9662;</span>
  </button>
  <div class="ap-build-toggle-row ap-build-toggle-row--master ap-build-dock-panel">
    <div class="ap-build-toggle ap-build-toggle--master" role="group" aria-label="Build">
      <div class="ap-build-toggle-tier ap-build-toggle-tier--family">
        <button type="button" class="ap-build-chip ap-build-family-chip" data-family="re">RE</button>
        <button type="button" class="ap-build-chip ap-build-family-chip" data-family="surge">Surge</button>
      </div>
      <div class="ap-build-toggle-tier ap-build-toggle-tier--variant ap-build-toggle-tier--variant-re">
        <button type="button" class="ap-build-chip ap-build-variant-chip" data-build="re-111">111/313</button>
        <button type="button" class="ap-build-chip ap-build-variant-chip" data-build="re-333">333</button>
      </div>
      <div class="ap-build-toggle-tier ap-build-toggle-tier--variant ap-build-toggle-tier--variant-surge">
        <button type="button" class="ap-build-chip ap-build-variant-chip" data-build="surge-111">111</button>
        <button type="button" class="ap-build-chip ap-build-variant-chip" data-build="surge-222">222</button>
        <button type="button" class="ap-build-chip ap-build-variant-chip" data-build="surge-333">333</button>
      </div>
    </div>
  </div>
</div>

<span class="ap-calc-preset-group" role="group" aria-label="Preset slot"><span class="ap-calc-preset-label">Preset</span><button type="button" class="ap-calc-preset" data-preset="1">1</button><button type="button" class="ap-calc-preset" data-preset="2">2</button><button type="button" class="ap-calc-preset" data-preset="3">3</button></span>

<!-- Load Character (the primary button) and Export/Import/Reset.
     Export, Import and Load Character open the popovers at the end of this
     block, anchored to the toolbar. Load Character takes a name or Bible
     link: bible-import.js fetches that character's page and feeds the same
     Import path (same validation, unknown options are skipped).
     data-proxy on .bible-import-control is the optional https URL of a proxy
     that returns the page (scripts/bible-proxy/worker.js); empty means the
     browser asks lostark.bible directly, which Bible's missing CORS headers
     refuse. The fallback lives in the Load Character popover under "Load not
     working?": the page-source box takes the same page pasted by hand, and
     the Bible Import bookmarklet (wired up by bible-import.js; drag the link
     to a bookmarks bar, then click it on a loaded lostark.bible character
     page; it redirects back here and the data flows through the same Import
     path). The bookmarklet's grip icon is a CSS ::before, not text inside the
     <a>, because a browser saves the link text as the bookmark title when it
     is dragged. -->
<div class="ap-calc-toolbar">
  <span class="bible-last-import" hidden><span class="bible-last-import-name" tabindex="0"></span><button type="button" class="bible-last-import-clear" aria-label="Forget the last imported character for this preset">&times;</button></span>
  <span class="bible-import-control" data-proxy="https://bible-relay.interlockme.workers.dev/">
    <button type="button" class="bible-load-open">Load Character</button>
  </span>
  <button type="button" class="ap-calc-export">Export</button>
  <button type="button" class="ap-calc-import">Import</button>
  <button type="button" class="ap-calc-reset" title="Reset every field to its default">Reset</button>
  <span class="ap-calc-popover" data-popover="export" hidden>
    <span class="ap-calc-popover-title" id="ap-calc-popover-title-export">Export Preset <span class="ap-calc-popover-preset-num"></span></span>
    <textarea class="ap-calc-popover-textarea" aria-labelledby="ap-calc-popover-title-export" readonly rows="4" spellcheck="false"></textarea>
    <span class="ap-calc-popover-actions">
      <button type="button" class="ap-calc-popover-copy">Copy to Clipboard</button>
      <button type="button" class="ap-calc-popover-download">Download .json</button>
      <button type="button" class="ap-calc-popover-close">Close</button>
    </span>
    <span class="ap-calc-popover-msg" aria-live="polite"></span>
  </span>
  <span class="ap-calc-popover" data-popover="import" hidden>
    <span class="ap-calc-popover-title" id="ap-calc-popover-title-import">Import into Preset <span class="ap-calc-popover-preset-num"></span></span>
    <textarea class="ap-calc-popover-textarea" aria-labelledby="ap-calc-popover-title-import" rows="4" spellcheck="false" placeholder="Paste exported JSON here, or choose a file below."></textarea>
    <input type="file" class="ap-calc-popover-file" aria-label="Choose a JSON file to import" accept="application/json,.json">
    <span class="ap-calc-popover-actions">
      <button type="button" class="ap-calc-popover-load">Load</button>
      <button type="button" class="ap-calc-popover-close">Cancel</button>
    </span>
    <span class="ap-calc-popover-msg" aria-live="polite"></span>
  </span>
  <div class="ap-calc-popover bible-load-popover" data-popover="bible" hidden>
    <span class="ap-calc-popover-title" id="ap-calc-popover-title-bible">Load a character from Lost Ark Bible</span>
    <span class="bible-load-row">
      <input type="text" class="bible-load-input" aria-labelledby="ap-calc-popover-title-bible" placeholder="Character name or Bible link" maxlength="300" autocomplete="off" autocapitalize="off" spellcheck="false">
      <select class="bible-load-region" aria-label="Region (NA is North America, CE is Central Europe)"><option value="NA">NA</option><option value="CE">CE</option></select>
    </span>
    <span class="ap-calc-popover-actions">
      <button type="button" class="bible-load-go">Load</button>
      <button type="button" class="ap-calc-popover-close">Cancel</button>
    </span>
    <span class="bible-load-info">
      <span class="ap-calc-popover-msg" aria-live="polite"></span>
      <span class="bible-load-note">Loads your Bible profile into the active preset. Make sure your Bible Raid Loadout is the one you want used, and update your profile if needed.</span>
    </span>
    <details class="bible-load-manual">
      <summary>Load not working?</summary>
      <div class="bible-load-route">
        <span class="bible-load-route-title">Use the bookmarklet</span>
        <span class="bible-load-bm-row">
          <a href="#" class="bible-import-bookmarklet">Bible Import</a>
          <span class="bible-load-bm-text">Drag it to your bookmarks bar, then click it on a loaded Bible character page.</span>
        </span>
      </div>
      <div class="bible-load-route">
        <span class="bible-load-route-title">Paste the character data</span>
        <ol class="bible-load-steps">
          <li>Type the character's name above, then <a class="bible-load-page-link" href="https://lostark.bible/" target="_blank" rel="noopener noreferrer">open its data on Bible</a>.</li>
          <li>Select all (Ctrl+A) and copy (Ctrl+C). Use Cmd on a Mac.</li>
          <li>Paste it below and press Import.</li>
        </ol>
        <textarea class="ap-calc-popover-textarea bible-load-source" aria-label="Bible character data" rows="3" spellcheck="false" placeholder="Paste the character data here."></textarea>
        <span class="ap-calc-popover-actions">
          <button type="button" class="bible-load-paste">Import</button>
        </span>
      </div>
    </details>
  </div>
</div>
</div>

<!-- Import result and any skipped-field warnings from the Bible Import
     bookmarklet. A <div> rather than a <p>: the <ul> is block-level, and an
     HTML5 parser closes an open <p> right before it, which would move the
     list out of this container. Hidden by CSS while the status and the list
     are both empty; the button in the corner empties them (bible-import.js). -->
<div class="ap-calc-notice">
  <span class="bible-import-status" aria-live="polite"></span>
  <ul class="bible-import-warnings" hidden></ul>
  <button type="button" class="bible-import-clear" aria-label="Dismiss import result"><svg viewBox="0 0 12 12" aria-hidden="true" focusable="false"><path d="M2 2l8 8M10 2l-8 8" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
</div>

<div class="ap-calc-layout">

<!-- Fixed Gear: filled out once to match your character, organized by
     which final stat each field feeds - not by which item slot it's on,
     since a ring's Crit Rate roll and its Crit Dmg roll matter for
     completely different totals, so they are not scattered across
     unrelated groups (Rings/Bracelet/Ark Grid/Engravings). -->
<div class="ap-calc-gear">

  <!-- Crit Rate -->
  <div class="ap-calc-group ap-calc-group--crit-rate">
    <div class="ap-calc-group-title">Crit Rate</div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-crit-stat" title="Crit Stat as shown in your character profile.">Crit Stat</label>
      <span class="ap-value-display" data-for="ap-crit-stat"></span>
      <input type="number" id="ap-crit-stat" class="ap-crit-stat" min="0" max="900" step="1" value="658">
    </div>
    <div class="ap-calc-field-row ap-calc-field-row-pair">
      <label class="ap-calc-field-label">Rings</label>
      <div class="ap-calc-pair">
        <select id="ap-ring1-rate" class="ap-ring1-rate" aria-label="Ring 1 Crit Rate">
          <option value="None">None</option>
          <option value="Low">0.40%</option>
          <option value="Mid" selected>0.95%</option>
          <option value="High">1.55%</option>
        </select>
        <select id="ap-ring2-rate" class="ap-ring2-rate" aria-label="Ring 2 Crit Rate">
          <option value="None">None</option>
          <option value="Low">0.40%</option>
          <option value="Mid" selected>0.95%</option>
          <option value="High">1.55%</option>
        </select>
      </div>
    </div>
    <div class="ap-calc-field-row ap-calc-field-row-pair">
      <label class="ap-calc-field-label">Bracelet</label>
      <div class="ap-calc-pair">
        <select id="ap-bracelet-rate" class="ap-bracelet-rate" aria-label="Bracelet Crit Rate Line 1">
          <option value="None">None</option>
          <option value="Low">3.40%</option>
          <option value="Mid" selected>4.20%</option>
          <option value="High">5.00%</option>
        </select>
        <select id="ap-bracelet-rate-2" class="ap-bracelet-rate-2" aria-label="Bracelet Crit Rate Line 2">
          <option value="None" selected>None</option>
          <option value="Low">3.40%</option>
          <option value="Mid">4.20%</option>
          <option value="High">5.00%</option>
        </select>
      </div>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-crushing-core">Chaos Core: Crushing</label>
      <span class="ap-value-display" data-for="ap-crushing-core"></span>
      <select id="ap-crushing-core" class="ap-crushing-core">
        <option value="None|0P" selected>None</option>
        <option value="Any|14P">14 Points</option>
        <option value="Relic|17P">Relic 17P</option>
        <option value="Relic|18P">Relic 18P</option>
        <option value="Relic|19P">Relic 19P</option>
        <option value="Relic|20P">Relic 20P</option>
        <option value="Ancient|17P">Ancient 17P</option>
        <option value="Ancient|18P">Ancient 18P</option>
        <option value="Ancient|19P">Ancient 19P</option>
        <option value="Ancient|20P">Ancient 20P</option>
      </select>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-adrenaline">Adrenaline</label>
      <span class="ap-value-display" data-for="ap-adrenaline"></span>
      <select id="ap-adrenaline" class="ap-adrenaline">
        <option value="Not Used">Not Used</option>
        <option value="0 Nodes">0 Nodes</option>
        <option value="1 Nodes">1 Node</option>
        <option value="2 Nodes">2 Nodes</option>
        <option value="3 Nodes">3 Nodes</option>
        <option value="4 Nodes" selected>4 Nodes</option>
      </select>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-adrenaline-uptime" title="% of damage dealt at 6 Adrenaline stacks. The Crit Rate bonus needs all 6 stacks, so it scales by this alone. The Attack Power bonus applies per stack, so it gets partial credit while stacks are rebuilt.">Adrenaline Uptime %</label>
      <input type="number" id="ap-adrenaline-uptime" class="ap-adrenaline-uptime" min="0" max="100" step="1" value="97">
    </div>
    <!-- Flash Orb Uptime sits with the other Crit Rate inputs even though it
         comes from the Support's engraving rather than the player's own gear.
         Muted row plus a WARN pill: the orbs are random, so this is off by
         default and best left at 0 unless a reader has real uptime data. -->
    <div class="ap-calc-field-row ap-calc-field-row-muted">
      <label class="ap-calc-field-label" for="ap-flash-orb-uptime" title="+15% Crit Rate, scaled by the Support's Drops of Ether engraving.">Flash Orb Uptime %</label>
      <span class="ap-brace-warn-icon ap-flash-orb-warn" title="Getting these orbs at all is pure RNG - they'll shift your best setup, but they're not worth planning around unless you like seeing white numbers most of the time.">WARN</span>
      <span class="ap-value-display" data-for="ap-flash-orb-uptime"></span>
      <input type="number" id="ap-flash-orb-uptime" class="ap-flash-orb-uptime" min="0" max="100" step="1" value="0">
    </div>
    <!-- Multi-Crit: off uses the current NA rules (Crit Rate capped at 100%);
         on keeps counting it past 100% (live on KR, not yet on NA). Muted
         row plus a WARN pill, like Flash Orb Uptime and Optimized Training 1,
         because it does not apply to NA yet. Unchecked by default: when it
         reaches NA, tick it here and drop the muted class and the WARN pill. -->
    <div class="ap-calc-field-row ap-calc-field-row-muted">
      <label class="ap-calc-field-label" for="ap-multi-crit" title="Off: Crit Rate caps at 100%. On: it keeps counting, and every extra 100% adds another Crit Dmg bonus.">Multi-Crit (KR)</label>
      <span class="ap-brace-warn-icon ap-multi-crit-warn" title="Live on KR, not on NA yet. Leave it off unless you want to preview how your setup scores once it arrives.">WARN</span>
      <span class="ap-ot1-controls">
        <span class="ap-value-display" data-for="ap-multi-crit"></span>
        <input type="checkbox" id="ap-multi-crit" class="ap-multi-crit">
      </span>
    </div>
  </div>

  <!-- Crit Damage -->
  <div class="ap-calc-group ap-calc-group--crit-dmg">
    <div class="ap-calc-group-title">Crit Damage</div>
    <div class="ap-calc-field-row ap-calc-field-row-pair">
      <label class="ap-calc-field-label">Rings</label>
      <div class="ap-calc-pair">
        <select id="ap-ring1-dmg" class="ap-ring1-dmg" aria-label="Ring 1 Crit Damage">
          <option value="None">None</option>
          <option value="Low">1.10%</option>
          <option value="Mid">2.40%</option>
          <option value="High" selected>4.00%</option>
        </select>
        <select id="ap-ring2-dmg" class="ap-ring2-dmg" aria-label="Ring 2 Crit Damage">
          <option value="None">None</option>
          <option value="Low">1.10%</option>
          <option value="Mid">2.40%</option>
          <option value="High" selected>4.00%</option>
        </select>
      </div>
    </div>
    <div class="ap-calc-field-row ap-calc-field-row-pair">
      <label class="ap-calc-field-label">Bracelet</label>
      <div class="ap-calc-pair">
        <select id="ap-bracelet-dmg" class="ap-bracelet-dmg" aria-label="Bracelet Crit Damage Line 1">
          <option value="None">None</option>
          <option value="Low" selected>6.80%</option>
          <option value="Mid">8.40%</option>
          <option value="High">10.00%</option>
        </select>
        <select id="ap-bracelet-dmg-2" class="ap-bracelet-dmg-2" aria-label="Bracelet Crit Damage Line 2">
          <option value="None" selected>None</option>
          <option value="Low">6.80%</option>
          <option value="Mid">8.40%</option>
          <option value="High">10.00%</option>
        </select>
      </div>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-swift-core">Chaos Core: Swift</label>
      <span class="ap-value-display" data-for="ap-swift-core"></span>
      <select id="ap-swift-core" class="ap-swift-core">
        <option value="None|0P" selected>None</option>
        <option value="Any|14P">14 Points</option>
        <option value="Relic|17P">Relic 17P</option>
        <option value="Relic|18P">Relic 18P</option>
        <option value="Relic|19P">Relic 19P</option>
        <option value="Relic|20P">Relic 20P</option>
        <option value="Ancient|17P">Ancient 17P</option>
        <option value="Ancient|18P">Ancient 18P</option>
        <option value="Ancient|19P">Ancient 19P</option>
        <option value="Ancient|20P">Ancient 20P</option>
      </select>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-kbw">Keen Blunt Weapon</label>
      <span class="ap-value-display" data-for="ap-kbw"></span>
      <select id="ap-kbw" class="ap-kbw">
        <option value="Not Used">Not Used</option>
        <option value="0 Nodes">0 Nodes</option>
        <option value="1 Nodes">1 Node</option>
        <option value="2 Nodes">2 Nodes</option>
        <option value="3 Nodes">3 Nodes</option>
        <option value="4 Nodes" selected>4 Nodes</option>
      </select>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-kbw-stone">Ability Stone: Keen Blunt Weapon</label>
      <span class="ap-value-display" data-for="ap-kbw-stone"></span>
      <select id="ap-kbw-stone" class="ap-kbw-stone">
        <option value="0 Lv." selected>Lv. 0</option>
        <option value="1 Lv.">Lv. 1</option>
        <option value="2 Lv.">Lv. 2</option>
        <option value="3 Lv.">Lv. 3</option>
        <option value="4 Lv.">Lv. 4</option>
      </select>
    </div>
  </div>

  <!-- Crit Hit Damage -->
  <div class="ap-calc-group ap-calc-group--oncrit-dmg">
    <div class="ap-calc-group-title">Crit Hit Damage</div>
    <div class="ap-calc-field-row ap-calc-field-row-pair">
      <label class="ap-calc-field-label">Bracelet</label>
      <div class="ap-calc-pair ap-calc-pair-checks">
        <label class="ap-calc-pair-check" title="Checked if your bracelet rolled a + Crit Hit Dmg dual line - each dual line adds +1.5% Crit Hit Dmg multiplicatively.">
          <span class="ap-value-display">(1.50%)</span>
          <input type="checkbox" id="ap-crit-rate-dual" class="ap-crit-rate-dual" checked>
          <span class="ap-calc-pair-check-label">1</span>
        </label>
        <label class="ap-calc-pair-check" title="Checked if your bracelet rolled a + Crit Hit Dmg dual line - each dual line adds +1.5% Crit Hit Dmg multiplicatively.">
          <span class="ap-value-display">(1.50%)</span>
          <input type="checkbox" id="ap-crit-dmg-dual" class="ap-crit-dmg-dual" checked>
          <span class="ap-calc-pair-check-label">2</span>
        </label>
      </div>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-flashy-atk">Chaos Core: Flashy Attack</label>
      <span class="ap-value-display" data-for="ap-flashy-atk"></span>
      <select id="ap-flashy-atk" class="ap-flashy-atk">
        <option value="None">None</option>
        <option value="Epic-Leg 10P">Epic-Leg 10P</option>
        <option value="Relic 17P">Relic 17P</option>
        <option value="Ancient 17P" selected>Ancient 17P</option>
      </select>
    </div>
  </div>

  <!-- Additional Damage -->
  <div class="ap-calc-group ap-calc-group--add-dmg">
    <div class="ap-calc-group-title">Additional Damage</div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-weapon-quality">Weapon Quality</label>
      <span class="ap-value-display" data-for="ap-weapon-quality"></span>
      <input type="number" id="ap-weapon-quality" class="ap-weapon-quality" min="0" max="100" step="1" value="100">
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-necklace">Necklace</label>
      <select id="ap-necklace" class="ap-necklace">
        <option value="None">None</option>
        <option value="Low">0.70%</option>
        <option value="Mid">1.60%</option>
        <option value="High" selected>2.60%</option>
      </select>
    </div>
    <div class="ap-calc-field-row ap-calc-field-row-pair">
      <label class="ap-calc-field-label">Bracelet</label>
      <div class="ap-calc-pair">
        <select id="ap-bracelet-addA" class="ap-bracelet-addA" aria-label="Bracelet Additional Damage Line 1">
          <option value="None" selected>None</option>
          <option value="Low">3.00%</option>
          <option value="Mid">3.50%</option>
          <option value="High">4.00%</option>
        </select>
        <select id="ap-bracelet-addB" class="ap-bracelet-addB" title="vs Demons" aria-label="Bracelet Additional Damage Line 2 (vs Demons/Archdemon)">
          <option value="None" selected>None</option>
          <option value="Low">2.50%</option>
          <option value="Mid">3.00%</option>
          <option value="High">3.50%</option>
        </select>
      </div>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-astrogem-lv">Astrogem Level</label>
      <span class="ap-value-display" data-for="ap-astrogem-lv"></span>
      <input type="number" id="ap-astrogem-lv" class="ap-astrogem-lv" min="0" max="120" step="1" value="59">
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-sh-pet">Stronghold Pet</label>
      <span class="ap-value-display" data-for="ap-sh-pet"></span>
      <select id="ap-sh-pet" class="ap-sh-pet">
        <option value="None">None</option>
        <option value="Low">Rare</option>
        <option value="Mid">Epic</option>
        <option value="High" selected>Legendary</option>
      </select>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-stable-atk">Chaos Core: Stable Attack</label>
      <span class="ap-value-display" data-for="ap-stable-atk"></span>
      <select id="ap-stable-atk" class="ap-stable-atk">
        <option value="None|0P" selected>None</option>
        <option value="Any|14P">14 Points</option>
        <option value="Relic|17P">Relic 17P</option>
        <option value="Relic|18P">Relic 18P</option>
        <option value="Relic|19P">Relic 19P</option>
        <option value="Relic|20P">Relic 20P</option>
        <option value="Ancient|17P">Ancient 17P</option>
        <option value="Ancient|18P">Ancient 18P</option>
        <option value="Ancient|19P">Ancient 19P</option>
        <option value="Ancient|20P">Ancient 20P</option>
      </select>
    </div>
  </div>

</div> <!-- end ap-calc-gear -->

<!-- Live: the stuff you actually re-toggle per pull/party, plus the result
     grid and verification numbers it feeds - kept together so nothing you
     change often is more than a glance away from its effect. -->
<div class="ap-calc-live">

  <!-- Evolution Damage's inputs: Karmic Leap Rank, and Optimized Training 1,
       which adds a flat +5% Evo Dmg. Yearning, the other Evo Dmg source,
       lives in Party & Positioning below. This card sits above Party
       because both are read together when working out what to run. -->
  <div class="ap-calc-group ap-calc-group--evo-dmg">
    <div class="ap-calc-group-title">Evolution Damage</div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-evo-karma">Karmic Leap Rank</label>
      <span class="ap-value-display" data-for="ap-evo-karma"></span>
      <select id="ap-evo-karma" class="ap-evo-karma">
        <option value="1">1</option>
        <option value="2">2</option>
        <option value="3">3</option>
        <option value="4">4</option>
        <option value="5">5</option>
        <option value="6" selected>6</option>
      </select>
    </div>
    <!-- Blunt Thorn Lv 2 replaces Standing Striker Lv 2 as the Tier 5 node. The
         readout beside the checkbox is Blunt Thorn's damage against Standing
         Striker's for the current setup and rules (filled in by
         renderBluntThornNote; its title holds the full sentence). -->
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-blunt-thorn" title="Replaces Standing Striker 2. Crit Rate caps at 80% and the excess becomes Evo Dmg (NA: 15% + 150%, max 75%. KR: 19% + 140%).">Blunt Thorn 2</label>
      <span class="ap-ot1-controls">
        <span class="ap-value-display ap-blunt-thorn-note">—</span>
        <input type="checkbox" id="ap-blunt-thorn" class="ap-blunt-thorn">
      </span>
    </div>
    <!-- Optimized Training Lv 1 shares the Keen Sense/Limit Break pool of 3
         keystone levels, so checking this leaves only 2 for them (see
         EVOLUTION_SPLITS_OT1 in ark-passive-calculator.js) and adds a fixed
         +5% Evo Dmg. Its cooldown reduction is deliberately not modeled.
         Same muted row + WARN pill as Flash Orb Uptime in Party & Positioning. The Top
         Combinations readout shows .ap-ot1-tag while this is on. -->
    <div class="ap-calc-field-row ap-calc-field-row-muted">
      <label class="ap-calc-field-label" for="ap-ot1" title="Takes 1 of the 3 combined Keen Sense/Limit Break levels, and adds a fixed +5% Evo Dmg. Its Cooldown Reduction isn't modeled.">Optimized Training 1</label>
      <span class="ap-brace-warn-icon ap-ot1-warn" title="Only check this if you'd run Optimized Training 1 for its cooldown reduction. That reduction isn't calculated here, so this just locks in the split and the +5% Evo Dmg.">WARN</span>
      <!-- Readout + checkbox share one wrapper so they stay together on the right. -->
      <span class="ap-ot1-controls">
        <span class="ap-value-display" data-for="ap-ot1"></span>
        <input type="checkbox" id="ap-ot1" class="ap-ot1">
      </span>
    </div>
  </div>

  <div class="ap-calc-party-card">
    <div class="ap-calc-group-title">Party &amp; Positioning</div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-crit-syn1" title="A flat +10% Crit Rate party synergy buff.">Crit Rate Synergy 1</label>
      <span class="ap-value-display" data-for="ap-crit-syn1"></span>
      <input type="checkbox" id="ap-crit-syn1" class="ap-crit-syn1">
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-crit-syn2" title="A flat +10% Crit Rate party synergy buff.">Crit Rate Synergy 2</label>
      <span class="ap-value-display" data-for="ap-crit-syn2"></span>
      <input type="checkbox" id="ap-crit-syn2" class="ap-crit-syn2">
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-crit-hit-syn-1" title="A flat +8% Crit Hit Damage party synergy buff, multiplicative.">Crit Hit Damage Synergy 1</label>
      <span class="ap-value-display" data-for="ap-crit-hit-syn-1"></span>
      <input type="checkbox" id="ap-crit-hit-syn-1" class="ap-crit-hit-syn-1">
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-crit-hit-syn-2" title="A flat +8% Crit Hit Damage party synergy buff, multiplicative.">Crit Hit Damage Synergy 2</label>
      <span class="ap-value-display" data-for="ap-crit-hit-syn-2"></span>
      <input type="checkbox" id="ap-crit-hit-syn-2" class="ap-crit-hit-syn-2">
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-yearning" title="+14% Evo Dmg while active, used to determine if a Support is present for all relevant bonuses and calculations.">Support: Passionate Dance</label>
      <span class="ap-value-display" data-for="ap-yearning"></span>
      <input type="checkbox" id="ap-yearning" class="ap-yearning" checked>
    </div>
    <!-- Support's Crit Rate/Crit Dmg bracelet lines - flat party buffs off
         Support's own bracelet, same "option text shows the exact %"
         convention as the Rings/Bracelet pairs above (see
         updateInputDisplays' comment), so no separate ap-value-display
         span. Gated off .ap-yearning the same UI-only way as Flash Orb
         Uptime/Strength Orb Uptime/Support AP Buff Uptime just below (see
         enforceGearSupportUptimeGate) - only meaningful while a Support is
         actually in the party. These lines also carry an "Ally Atk. Power
         Enhancement +2/2.5/3%" component in Arsonistic's SupBrace sheet;
         deliberately not modeled here (no separate AP input/mechanic added
         for it) rather than bolting it onto SUPPORT_AP_BUFF_COEFFICIENT,
         which is a differently-shaped sqrt(WP*MainStat)-scaled buff, not a
         flat Attack Power % - folding a flat % into that coefficient would
         misrepresent what it's calibrated against. -->
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-support-crit-rate-bracelet" title="Support's Crit Rate bracelet line - Low/Mid/High +1.8/2.1/2.5% Crit Rate for the party.">Support: Crit Rate Bracelet</label>
      <select id="ap-support-crit-rate-bracelet" class="ap-support-crit-rate-bracelet">
        <option value="None" selected>None</option>
        <option value="Low">1.80%</option>
        <option value="Mid">2.10%</option>
        <option value="High">2.50%</option>
      </select>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-support-crit-dmg-bracelet" title="Support's Crit Dmg bracelet line - Low/Mid/High +3.6/4.2/4.8% Crit Dmg for the party.">Support: Crit Dmg Bracelet</label>
      <select id="ap-support-crit-dmg-bracelet" class="ap-support-crit-dmg-bracelet">
        <option value="None" selected>None</option>
        <option value="Low">3.60%</option>
        <option value="Mid">4.20%</option>
        <option value="High">4.80%</option>
      </select>
    </div>
    <div class="ap-calc-field-row">
      <label class="ap-calc-field-label" for="ap-back-attack-rate" title="Enter the 'Back Attack Rate' % from Combat Analyzer's Overview tab. Only applies to the share of your DPS that's a Back Attack.">Back Attack Rate %</label>
      <input type="number" id="ap-back-attack-rate" class="ap-back-attack-rate" min="0" max="100" step="1" value="85">
    </div>
  </div>

  <!-- The results stay in view while the inputs are edited: only this
       wrapper is sticky, because Evolution Damage and Party & Positioning
       above it are tall enough that a sticky column holding all of it would
       not fit a laptop-height viewport. -->
  <div class="ap-calc-live-sticky">

  <!-- Top Combinations: the 5 best Evolution split x Keystone pair
       combos, ranked by % of the best. The header carries the state chip
       (Best, 2nd ... 5th, or Pinned) and the pin button; the tabs hold one
       combo each (split over keystone pair); the readout below shows the
       selected combo's % of best and its gap. The rows are fixed in the
       markup (data-rank 1-5) and JS re-sorts and re-labels them in place
       each update, since which combo ranks where changes with the inputs. -->
  <!-- A tab click previews that rank's stats in the Base / Best card below
       without changing any calculation - see renderGrid's own comment. Not
       saved/exported - see apCalcSelection's own comment in the JS. The
       keyboard/screen-reader control is the role="button" label inside each
       row, not the row itself. -->
  <!-- The single pin button (.ap-result-pin) pins the selected combo:
       pinning makes it the fixed base every comparison panel below
       (Bracelet, Accessory, ArkGrid, Engraving) computes against, instead of
       the true best - see bestComboFor/update's own comments in the JS. It
       stays in the header (disabled and invisible while rank 1 is selected,
       so the header never changes height) since rank 1 is already the
       default base with nothing to pin to. Lucide's "pin" icon (MIT-licensed,
       https://lucide.dev), same stroke-icon convention as the copy icon
       elsewhere in this file. -->
  <div class="ap-calc-results">
    <div class="ap-calc-results-title">
      <span>Top Combinations</span>
      <button type="button" class="ap-result-pin" aria-pressed="false" aria-label="Pin this combo as the comparison base" title="Pin this combo as the base for every comparison on this page, instead of the true best. Click again to unpin." disabled>
        <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">
          <path d="M12 17v5"></path>
          <path d="M9 10.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H8a2 2 0 0 0 0 4 1 1 0 0 1 1 1z"></path>
        </svg>
        <span class="ap-result-pin-text">Pin</span>
      </button>
      <span class="ap-result-state">Best</span>
    </div>
    <div class="ap-result-tabs">
    <div class="ap-calc-result-row" data-rank="1">
      <span class="ap-result-combo" role="button" tabindex="0" aria-label="Preview this combo&#39;s stats in the Base / Best card"><span class="ap-result-split">—</span><span class="ap-result-pair">—</span></span>
    </div>
    <div class="ap-calc-result-row" data-rank="2">
      <span class="ap-result-combo" role="button" tabindex="0" aria-label="Preview this combo&#39;s stats in the Base / Best card"><span class="ap-result-split">—</span><span class="ap-result-pair">—</span></span>
    </div>
    <div class="ap-calc-result-row" data-rank="3">
      <span class="ap-result-combo" role="button" tabindex="0" aria-label="Preview this combo&#39;s stats in the Base / Best card"><span class="ap-result-split">—</span><span class="ap-result-pair">—</span></span>
    </div>
    <div class="ap-calc-result-row" data-rank="4">
      <span class="ap-result-combo" role="button" tabindex="0" aria-label="Preview this combo&#39;s stats in the Base / Best card"><span class="ap-result-split">—</span><span class="ap-result-pair">—</span></span>
    </div>
    <div class="ap-calc-result-row" data-rank="5">
      <span class="ap-result-combo" role="button" tabindex="0" aria-label="Preview this combo&#39;s stats in the Base / Best card"><span class="ap-result-split">—</span><span class="ap-result-pair">—</span></span>
    </div>
    </div>
    <div class="ap-result-readout">
      <div class="ap-result-readout-name"><span class="ap-result-readout-head"><span class="ap-result-readout-ot1" hidden>OT1</span><span class="ap-result-readout-split">—</span><span class="ap-result-readout-bt" hidden title="Blunt Thorn 2 is enabled.">BT2</span><span class="ap-ot1-tag" hidden title="Optimized Training 1 is enabled. The DPS figure is your best setup with it vs. your best setup without it. Its CDR isn't modeled.">—</span><span class="ap-bt-tag" hidden title="Your best setup with Blunt Thorn 2 vs. your best with Standing Striker 2.">—</span></span><span class="ap-result-readout-pair">—</span></div>
      <div class="ap-result-readout-pct"><span class="ap-result-pct">—</span><span class="ap-result-delta">—</span></div>
    </div>
  </div>


  <!-- Base Setup vs the selected combo: one tile per stat with the Best
       value large, the gap to Base beside it and the Base value under it.
       The header's .ap-stat-card-title is the title the JS rewrites ("Best",
       "2nd Best", "Pinned") and the card carries the previewed/pinned state
       classes. The Crit Dmg tile includes Breaking Moon's Crit Dmg add on
       Surge 111, flagged by .ap-tz-tag (hidden on every other build).
       The Optimized Training 1 DPS cost lives in the Top Combinations readout
       (.ap-ot1-tag), not here. -->
  <div class="ap-calc-summary">
    <div class="ap-stat-card ap-stat-card-best ap-stat-table">
      <div class="ap-stat-row ap-stat-row--head">
        <span class="ap-stat-head-label">Base → <span class="ap-stat-card-title">Best</span></span>
        <span class="ap-stat-col-title">Diff</span>
      </div>
      <div class="ap-stat-tiles">
      <div class="ap-stat-row"><span class="ap-summary-label ap-summary-label--critrate" title="The capped, uptime-weighted Crit Rate the DPS math actually uses (accounts for buffs overlapping and hitting the 100% cap).">Eff. Crit Rate</span><span class="ap-summary-best-crit ap-summary-value">—</span><span class="ap-stat-delta">—</span><span class="ap-summary-base-critrate ap-summary-value">—</span></div>
      <div class="ap-stat-row"><span class="ap-summary-label ap-summary-label--critrate" title="Crit Rate when all bonuses stack at full value, uncapped. It can read over 100%.">Peak Crit Rate</span><span class="ap-summary-best-crit-peak ap-summary-value">—</span><span class="ap-stat-delta">—</span><span class="ap-summary-base-critrate-peak ap-summary-value">—</span><span class="ap-orb-tag" hidden title="Includes Flash Orb at its full value when Flash Orb Uptime % is set above 0.">ORB</span></div>
      <div class="ap-stat-row"><span class="ap-summary-label ap-summary-label--critdmg">Crit Dmg</span><span class="ap-summary-best-critdmg ap-summary-value">—</span><span class="ap-stat-delta">—</span><span class="ap-summary-base-critdmg ap-summary-value">—</span><span class="ap-tz-tag" hidden>T→Z</span></div>
      <div class="ap-stat-row"><span class="ap-summary-label ap-summary-label--oncrit">Crit Hit Dmg</span><span class="ap-summary-best-oncrit ap-summary-value">—</span><span class="ap-stat-delta">—</span><span class="ap-summary-base-oncrit ap-summary-value">—</span></div>
      <div class="ap-stat-row"><span class="ap-summary-label ap-summary-label--evodmg">Evo Dmg</span><span class="ap-summary-best-evodmg ap-summary-value">—</span><span class="ap-stat-delta">—</span><span class="ap-summary-base-evodmg ap-summary-value">—</span></div>
      <div class="ap-stat-row"><span class="ap-summary-label ap-summary-label--adddmg">Add Dmg</span><span class="ap-summary-best-adddmg ap-summary-value">—</span><span class="ap-stat-delta">—</span><span class="ap-summary-base-adddmg ap-summary-value">—</span></div>
      </div>
    </div>
  </div>

  </div> <!-- end ap-calc-live-sticky -->

</div> <!-- end ap-calc-live -->

</div> <!-- end ap-calc-layout -->

<!-- Visual break between the Ark Passive setup above (feeds the grid/
     summary in .ap-calc-live) and the gear-comparison tools below
     (Gearing inputs + Bracelet/Accessory Line Comparison) - these read as
     one continuous block of cards otherwise, with nothing signaling that
     everything past this point is a different mode of the calculator
     (per-item "is this piece worth using" questions, not the "what's my
     best Ark Passive setup" question above). A plain horizontal rule
     wasn't enough to read as a SECTION break rather than just another
     rule between cards, so this pairs the line with a label. -->
<div class="ap-section-divider">
  <span class="ap-section-divider-label">Equipment Comparisons</span>
</div>

<!-- Wraps the 5 top-level <details> below (Character Data, Bracelet/
     Engraving/Accessory/Ark Grid Core Comparison) into one cohesive panel
     instead of 5 independently bordered/rounded boxes stacked with gaps
     between them - see .ap-gear-comp-group in extra.css for the actual
     styling and why it's done as an override rather than editing each
     box's own rule. Purely a styling hook; doesn't change any of the
     JS below, which already targets each <details> by its own class. -->
<div class="ap-gear-comp-group">

<!-- Gearing: shared Weapon Power / Attack Power inputs, read straight off
     your character panel. Lives as its OWN top-level section (not nested
     inside Bracelet Line Comparison below) because it's not
     bracelet-specific - it's the shared input set for all three
     "value my actual gear pieces" panels (Bracelet, and eventually
     Accessories / Ark Grid), each computed independently in the JS but
     all reading these same fields. Collapsed by default, same as before -
     most readers using the panels below are only here for the Ark
     Passive setup above and don't need this expanded. Base AP% still
     folds together its few small sources rather than tracking each one
     separately (hover the label for the full source list); Attack
     Power% is split into individual source fields below, so the
     running total is derived rather than hand-typed. -->
<details class="ap-gear-inputs">
  <summary>
    <span class="ap-gear-summary-text"><span class="ap-gear-title">Character Data</span><span class="ap-gear-summary-desc">Weapon Power, Main Stat and Attack Power inputs</span></span>
    <span class="ap-gear-optional-badge" title="Only feeds data to the sections below - skip this if you're not using them.">Optional</span>
  </summary>
  <div class="ap-brace-compare-inputs">
    <!-- Two cards side by side, same visual language as the Ark Passive
         grid's own Crit Rate/Crit Damage/etc. category cards above
         (.ap-calc-group inside .ap-calc-gear) - title + border-left
         accent, fields stacked in a single column inside each card (see
         the .ap-gear-card rules for why the old chip-style field-row
         layout is not used). The side-by-side placement is a single
         auto-fit grid (see .ap-gear-cards below) that only ever gives a
         card its minmax() minimum or more, so a card can never be squeezed
         narrower than its own content needs, and the "drop to 1 column"
         case falls out of that same rule. A fixed collapse breakpoint plus
         a second per-card breakpoint would be two hand-picked numbers that
         can disagree, leaving a band of widths where 2-up is active but
         neither card is comfortable and fields jump between inline and
         stacked (the same kind of threshold mismatch flagged in
         skill-setup.js's MASONRY_MIN_WIDTH note). -->
    <div class="ap-gear-cards">
      <div class="ap-gear-card ap-gear-card--basics">
        <p class="ap-gear-card-title">Weapon Power / Main Stat / Misc</p>
        <div class="ap-calc-field-row ap-calc-field-row-pair">
          <label class="ap-calc-field-label" title="Affects only the flat Weapon Power granted by lines below, not your Weapon Power.">Earrings</label>
          <div class="ap-calc-pair">
            <select id="ap-gear-wp-earring1" class="ap-gear-wp-earring1" aria-label="Earring 1 Weapon Power %">
              <option value="None">None</option>
              <option value="Low">0.8%</option>
              <option value="Mid" selected>1.8%</option>
              <option value="High">3%</option>
            </select>
            <select id="ap-gear-wp-earring2" class="ap-gear-wp-earring2" aria-label="Earring 2 Weapon Power %">
              <option value="None">None</option>
              <option value="Low">0.8%</option>
              <option value="Mid" selected>1.8%</option>
              <option value="High">3%</option>
            </select>
          </div>
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-gear-wp">Weapon Power</label>
          <input type="number" id="ap-gear-wp" class="ap-gear-wp ap-gear-input-wide" min="0" max="1000000" step="1" value="259216">
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-gear-wp-karma-lv" title="+0.1% Weapon Power per level. Affects only the flat Weapon Power granted by lines below, not your Weapon Power.">Karmic Enlightenment Level</label>
          <span class="ap-value-display" data-for="ap-gear-wp-karma-lv"></span>
          <input type="number" id="ap-gear-wp-karma-lv" class="ap-gear-wp-karma-lv ap-gear-input-narrow" min="0" max="30" step="1" value="30">
        </div>
        <div class="ap-calc-field-row ap-gear-ap-select-row">
          <label class="ap-calc-field-label" for="ap-gear-weapon-core" title="Chaos Core: Weapon's Weapon Power % AND Flat WP, both at once.">Chaos Core: Weapon</label>
          <span class="ap-value-display" data-for="ap-gear-weapon-core"></span>
          <select id="ap-gear-weapon-core" class="ap-gear-weapon-core">
            <option value="None|0P" selected>None</option>
            <option value="Any|10P">10 Points</option>
            <option value="Any|14P">14 Points</option>
            <option value="Relic|17P">Relic 17P</option>
            <option value="Relic|18P">Relic 18P</option>
            <option value="Relic|19P">Relic 19P</option>
            <option value="Relic|20P">Relic 20P</option>
            <option value="Ancient|17P">Ancient 17P</option>
            <option value="Ancient|18P">Ancient 18P</option>
            <option value="Ancient|19P">Ancient 19P</option>
            <option value="Ancient|20P">Ancient 20P</option>
          </select>
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-gear-main-stat">Main Stat (STR/DEX/INT)</label>
          <input type="number" id="ap-gear-main-stat" class="ap-gear-main-stat ap-gear-input-wide" min="0" max="2000000" step="1" value="854918">
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-gear-main-stat-pct" title="Stronghold Pet (+1%) + Equipped Skins: Legendary +2% each and Epic +1% each. Affects only the flat Main Stat granted by lines below, not your Main Stat.">Main Stat %</label>
          <input type="number" id="ap-gear-main-stat-pct" class="ap-gear-main-stat-pct ap-gear-input-narrow" min="0" max="15" step="0.1" value="9">
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-gear-gem-base-ap" title="The SUM of every socketed gem's Base AP% bonus (Lv.7 +0.6% / Lv.8 +0.8% / Lv.9 +1% / Lv.10 +1.2% each). As displayed on your character profile's Gem section.">Gem Base AP %</label>
          <input type="number" id="ap-gear-gem-base-ap" class="ap-gear-gem-base-ap ap-gear-input-narrow" min="0" max="13.2" step="0.1" value="13.2">
        </div>
        <div class="ap-calc-field-row ap-calc-field-row-pair">
          <label class="ap-calc-field-label" title="Your Ability Stone's own Base AP % bonus - a flat +1.5% if you have a 9/7, 10/6, or better roll (at 5+ engraving levels).">Ability Stone Base AP %</label>
          <div class="ap-calc-pair ap-gear-ability-stone-base-ap-pair">
            <span class="ap-value-display" data-for="ap-gear-ability-stone-base-ap"></span>
            <label class="ap-calc-pair-check">
              <span class="ap-calc-pair-check-label">9/7 or 10/6</span>
              <input type="checkbox" id="ap-gear-ability-stone-base-ap" class="ap-gear-ability-stone-base-ap" checked>
            </label>
          </div>
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-gear-flat-ap" title="Low +80 / Mid +195 / High +390.">Accessory Flat AP Bonuses</label>
          <input type="number" id="ap-gear-flat-ap" class="ap-gear-flat-ap ap-gear-input-narrow" min="0" max="2000" step="1" value="0">
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-gear-vambrace-grade" title="Your Vambrace's grade and level (Epic +10, say). Only its Basic Atk. Power matters here: its Main Stat and Weapon Power are already inside the totals above.">Vambrace</label>
          <span class="ap-value-display" data-for="ap-gear-vambrace-grade"></span>
          <select id="ap-gear-vambrace-grade" class="ap-gear-vambrace-grade">
            <option value="none" selected>None</option>
            <option value="epic">Epic</option>
            <option value="legendary">Legendary</option>
            <option value="relic">Relic</option>
            <option value="ancient">Ancient</option>
          </select>
          <input type="number" id="ap-gear-vambrace-level" class="ap-gear-vambrace-level ap-gear-input-narrow" min="0" max="25" step="1" value="0" aria-label="Vambrace level">
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-gear-support-uptime" title="Assumes an equally-geared support providing their AP buff.">Support AP Buff Uptime %</label>
          <input type="number" id="ap-gear-support-uptime" class="ap-gear-support-uptime ap-gear-input-narrow" min="0" max="100" step="1" value="98">
        </div>
      </div>

      <!-- The Attack Power readout sits under the Attack Power % card, in the
           column the shorter card leaves free. -->
      <div class="ap-gear-card-stack">
        <!-- Attack Power % sources: every field that folds into the running
             Attack Power % total lives in this one card - Ability Stone:
             Adrenaline and Atropine included, since they differ from
             Kazeros/Guardian/etc only in how each is implemented (its own
             toggle/table), not conceptually (see
             gearAttackPowerPercentTotal's own comment in the JS for how they
             fold in). Support is deliberately NOT in this card: it buffs
             Attack Power through a completely different mechanism (a flat
             AP-equivalent amount derived from your own Weapon Power/Main
             Stat, added before the Attack Power % multiply rather than being
             a term inside it - see supportApBuff's own comment in the JS),
             so it has no "% value" to contribute here and would just be dead
             weight inside a card titled "sources". It sits in the card on
             the left instead, alongside Weapon Power/Main Stat/etc. -->
        <div class="ap-gear-card ap-gear-card--ap-sources ap-gear-ap-section">
          <p class="ap-gear-card-title ap-gear-ap-sources-heading">Attack Power %<span class="ap-value-display ap-gear-ap-total-display" data-for="ap-gear-ap-total"></span></p>
          <div class="ap-calc-field-row ap-calc-field-row-pair">
            <label class="ap-calc-field-label" >Earrings</label>
            <div class="ap-calc-pair">
              <select id="ap-gear-ap-earring1" class="ap-gear-ap-earring1" aria-label="Earring 1 Attack Power %">
                <option value="None">None</option>
                <option value="Low">0.4%</option>
                <option value="Mid">0.95%</option>
                <option value="High" selected>1.55%</option>
              </select>
              <select id="ap-gear-ap-earring2" class="ap-gear-ap-earring2" aria-label="Earring 2 Attack Power %">
                <option value="None">None</option>
                <option value="Low">0.4%</option>
                <option value="Mid">0.95%</option>
                <option value="High" selected>1.55%</option>
              </select>
            </div>
          </div>
          <div class="ap-calc-field-row">
            <label class="ap-calc-field-label" for="ap-gear-ap-kazeros" title="Only applicable for Kazeros Raids, up to +2% Attack Power at max contribution.">Kazeros Raid Contribution</label>
            <span class="ap-value-display" data-for="ap-gear-ap-kazeros"></span>
            <input type="checkbox" id="ap-gear-ap-kazeros" class="ap-gear-ap-kazeros">
          </div>
          <div class="ap-calc-field-row">
            <label class="ap-calc-field-label" for="ap-gear-ap-guardian" title="Only applicable for Guardian Raids, +3% Attack Power at max contribution.">Guardian Raid Contribution</label>
            <span class="ap-value-display" data-for="ap-gear-ap-guardian"></span>
            <input type="checkbox" id="ap-gear-ap-guardian" class="ap-gear-ap-guardian">
          </div>
          <div class="ap-calc-field-row ap-gear-ap-select-row">
            <label class="ap-calc-field-label" for="ap-gear-ap-chaos-star" title="Chaos Core: Attack's Atk. Power % AND Flat AP, both at once.">Chaos Core: Attack</label>
            <span class="ap-value-display" data-for="ap-gear-ap-chaos-star"></span>
            <select id="ap-gear-ap-chaos-star" class="ap-gear-ap-chaos-star">
              <option value="None|0P">None</option>
              <option value="Any|10P">10 Points</option>
              <option value="Any|14P">14 Points</option>
              <option value="Relic|17P">Relic 17P</option>
              <option value="Relic|18P">Relic 18P</option>
              <option value="Relic|19P">Relic 19P</option>
              <option value="Relic|20P" selected>Relic 20P</option>
              <option value="Ancient|17P">Ancient 17P</option>
              <option value="Ancient|18P">Ancient 18P</option>
              <option value="Ancient|19P">Ancient 19P</option>
              <option value="Ancient|20P">Ancient 20P</option>
            </select>
          </div>
          <div class="ap-calc-field-row">
            <label class="ap-calc-field-label" for="ap-gear-ap-astrogem-lv" >Astrogem Atk. Power Level</label>
            <span class="ap-value-display" data-for="ap-gear-ap-astrogem-lv"></span>
            <input type="number" id="ap-gear-ap-astrogem-lv" class="ap-gear-ap-astrogem-lv" min="0" max="120" step="1" value="35">
          </div>
          <div class="ap-calc-field-row ap-gear-ap-select-row">
            <label class="ap-calc-field-label" for="ap-adrenaline-stone" title="A fixed 0.9% per stack plus this stone's own bonus (Lv.1 +0.48% / Lv.2 +0.60% / Lv.3 +0.83% / Lv.4 +0.95% per stack), both scaled by Adrenaline Uptime % with partial credit while stacks are rebuilt.">Ability Stone: Adrenaline</label>
            <span class="ap-value-display" data-for="ap-adrenaline-stone"></span>
            <select id="ap-adrenaline-stone" class="ap-adrenaline-stone">
              <option value="0 Lv." selected>Lv. 0</option>
              <option value="1 Lv.">Lv. 1</option>
              <option value="2 Lv.">Lv. 2</option>
              <option value="3 Lv.">Lv. 3</option>
              <option value="4 Lv.">Lv. 4</option>
            </select>
          </div>
          <div class="ap-calc-field-row">
            <label class="ap-calc-field-label" for="ap-gear-strength-orb-uptime" title="+10% Attack Power, scaled by the Support's Drops of Ether engraving.">Strength Orb Uptime %</label>
            <span class="ap-value-display" data-for="ap-gear-strength-orb-uptime"></span>
            <input type="number" id="ap-gear-strength-orb-uptime" class="ap-gear-strength-orb-uptime ap-gear-input-narrow" min="0" max="100" step="1" value="0">
          </div>
          <div class="ap-calc-field-row">
            <label class="ap-calc-field-label" for="ap-gear-atropine-uptime" title="+30% Attack Power for 10s. Usually 0-15% uptime in latest content.">Atropine Uptime %</label>
            <span class="ap-value-display" data-for="ap-gear-atropine-uptime"></span>
            <input type="number" id="ap-gear-atropine-uptime" class="ap-gear-atropine-uptime ap-gear-input-narrow" min="0" max="100" step="1" value="0">
          </div>
          <div class="ap-calc-field-row">
            <label class="ap-calc-field-label" for="ap-gear-ap-other" title="Anything not covered above - e.g. a temporary in-raid buff. Don't include AP % from Enlightenment nodes.">Other AP % Bonuses</label>
            <input type="number" id="ap-gear-ap-other" class="ap-gear-ap-other ap-gear-input-narrow" min="0" max="50" step="0.01" value="0">
          </div>
        </div>
      <!-- Actual Attack Power readout, computed from the same gearApTotal()
           formula the Bracelet Comparison's WP/AP rows below already use -
           see gearApBeforeAfter's own comment in the JS. Hidden until
           Weapon Power and Main Stat are both filled in (same guard as
           those rows). Three cumulative stages, not a single before/after
           pair: Base (every Attack Power % source except Adrenaline, no
           Support buff) -> Adrenaline (Adrenaline's AP bonus fully stacked,
           ignoring the Uptime % input, display only, still no Support) ->
           Attack Power (everything that applies in a raid, the total the
           calculator's AP-based math uses).
           The Adrenaline stage - its arrow AND value together - is hidden
           by the JS whenever Adrenaline is "Not Used" above, so the chain
           reads as a plain Base -> Attack Power step instead of implying a
           buff that isn't active. -->
      <div class="ap-gear-ap-readout" hidden>
        <span class="ap-gear-ap-readout-label">Attack Power</span>
        <span class="ap-gear-ap-readout-base" title="Your Attack Power, as calculated and displayed on your Character Profile.">&mdash;</span>
        <span class="ap-gear-ap-readout-adrenaline-stage">
          <span class="ap-gear-ap-readout-arrow">&rarr;</span>
          <span class="ap-gear-ap-readout-adrenaline" title="Your Attack Power with fully stacked Adrenaline.">&mdash;</span>
        </span>
        <span class="ap-gear-ap-readout-arrow">&rarr;</span>
        <span class="ap-gear-ap-readout-final" title="Your estimated Attack Power in a raid, factoring in every buff that applies (Support, Adrenaline, Atropine, Strength Orb) but excluding Enlightenment bonuses. This is the value used for the calculations.">&mdash;</span>
      </div>
      </div>
    </div>
  </div>
</details>

<!-- Bracelet Line Comparison: a different question than the grid above -
     "of the bracelet lines I have data for, which is worth the most DPS"
     rather than "what's my best Ark Passive setup". Values are computed
     against your Best Setup above with your currently-selected bracelet
     lines zeroed out first, so each % is that line's value on its own -
     see the JS comment above computeBraceletComparison() for the full
     methodology and the deliberate simplifications (Damage+CD is the
     sheet's own averaged flat+CDR estimate for its reference build,
     Stagger/Back-Attack DPS-share are fixed assumptions, Front Dmg/
     Non-positional Dmg are left out entirely). Deliberately full-width and
     OUTSIDE .ap-calc-live (which is position: sticky) - a stacked list of
     11 lines in that narrow sticky column was expanding a fixed-height
     column that's supposed to stay glance-able while you scroll the gear
     list; living here as a plain, non-sticky, full-width table gives it
     room to breathe horizontally instead of pushing that column's height
     around. -->
<details class="ap-brace-compare">
  <summary>
    <span class="ap-gear-summary-text"><span class="ap-gear-title">Bracelet Comparison</span><span class="ap-gear-summary-desc">Each candidate line valued on its own, ranked against your Best Setup</span></span>
  </summary>
  <div class="ap-brace-compare-body">
    <div class="ap-brace-compare-inputs">
      <!-- Build toggle now lives once, docked at the top of .ap-calc (see
           that block's own comment) instead of an echo copy here, so
           switching build mid-Bracelet-Comparison has no duplicate row.
           ap-brace-spec-build is the single real source of truth for the
           active build (this Spec Scaling math, the primary Ark Passive
           grid, and Engraving Comparison's derived RE/Surge Playstyle all
           read it) - kept as a real <select> so the existing generic
           input/select listener loop and the localStorage/Export/Import
           machinery (both keyed by element id, see collectFieldData/
           applyFieldData) keep working unmodified. Hidden because the
           actual control the reader sees/clicks is the single docked
           Build toggle - a real <button> group (two tiers, Family +
           Variant - see the ap-build-dock comment) that writes into this
           select's value and
           dispatch its "change" event (see initApCalcRoot's build-chip
           wiring), so clicking any one of them recomputes the whole
           calculator exactly as if this select had been changed
           directly.
           "re-313" is kept as a real option even though no chip writes
           it and BRACE_SPEC_BUILDS has no entry for it - purely so an
           old Export string or localStorage blob saved before the
           Family/Variant redesign still resolves to a real option
           instead of silently clearing to "" when assigned.
           syncBuildToggleUI normalizes it to "re-111" (see
           normalizeBraceSpecBuild) the first time it runs. -->
      <select id="ap-brace-spec-build" class="ap-brace-spec-build" hidden>
        <option value="re-111">RE 111/313</option>
        <option value="re-313">RE 313</option>
        <option value="re-333" selected>RE 333</option>
        <option value="surge-111">Surge 111</option>
        <option value="surge-222">Surge 222</option>
        <option value="surge-333">Surge 333</option>
      </select>
    </div>
    <table class="ap-brace-compare-table">
      <thead>
        <tr>
          <th class="ap-brace-th-label">Line</th>
          <th class="ap-brace-th-low">Low</th>
          <th class="ap-brace-th-mid">Mid</th>
          <th class="ap-brace-th-high">High</th>
        </tr>
      </thead>
      <tbody class="ap-brace-compare-rows"></tbody>
    </table>

    <!-- Bracelet vs. Bracelet: compares two WHOLE bracelets (5 real lines
         each - Spec Stat plus Basic Effect 2 (Crit Stat, Main Stat, or
         None - see that field's own comment below) plus 3 free picks from
         the same line pool the table above values one at a time). Bracelet
         A is the one you wear: its Weapon Power and Main Stat lines are
         backed out of the typed totals before either side is added.
         Bracelet B is the candidate. Both are compared against each other
         and against running no bracelet at all,
         including each bracelet's own best keystone (which can genuinely
         differ between two bracelets - see computeBraceletVsBracelet's own
         comment in the JS). Nested INSIDE Bracelet Line Comparison
         (collapsed by default, at the bottom) rather than its own
         top-level section, since it's really just a "combine several of
         the rows above at once, twice, and compare" extension of the same
         tool, not a separate question - and it's only as accurate as
         Ark Passive setup, Character Data, and this table's own inputs
         above are filled out, which is why it reads as a continuation of
         them rather than something you'd reach for on its own. -->
    <details class="ap-bvb">
      <summary>
        <span class="ap-gear-summary-text"><span class="ap-gear-title">Bracelet vs. Bracelet</span><span class="ap-gear-summary-desc">Your equipped bracelet against a candidate replacement, and both against neither</span></span>
      </summary>
      <div class="ap-brace-compare-body">
        <!-- Basic Effect 2: a bracelet's 2nd fixed line isn't guaranteed
             to be Crit Stat - it can also land as Main Stat (STR/DEX/INT),
             or as a real effect this calculator doesn't track at all
             (worth 0 here, same as picking "None" anywhere else on this
             page). Modeled as its own type <select> (crit/main/none)
             rather than assuming Crit like the old plain Crit Stat field
             did, with the Crit Stat and Main Stat inputs swapped in/out
             the same way each of the 3 free line rows below already swaps
             its own tier/mainstat pair for "stat_main" (see
             enforceBvbLineControls) - Main Stat here reuses that exact
             mainStatDeltaTotal/hasWpLine path in computeSingleBracelet,
             it's just contributed from a 4th, fixed-position source
             instead of one of the 3 free ones. Since a real bracelet
             can't roll Main Stat twice, picking Main Stat here disables
             "STR/DEX/INT" in all 3 free line dropdowns below and resets
             any of them still holding it back to None - same
             disable-and-reset treatment enforceBvbLineExclusivity already
             gives the 3 free lines' own duplicate types (see that
             function and EXCLUSIVE_GROUPS' own comment for
             the same "reset the stale side" precedent).

             Every field in Bracelet A/B (Spec Stat included) is deliberately
             id-less, same sandbox convention as Engraving Comparison below
             (see that section's own comment) - this whole card is a
             hypothetical, not the reader's real tracked setup, so nothing
             here should be saved/exported/reset-tracked. An earlier
             accessibility pass gave the two Spec Stat inputs a real id (to
             pair with label for=) without accounting for this - that
             silently pulled them into collectFieldData/applyFieldData while
             every sibling field in the same card stayed sandboxed. Fixed by
             using aria-label instead, same as Basic Effect/Line 3-5 already
             do - keep new accessibility work on this card off id/for. -->
        <div class="ap-bvb-cards">
          <div class="ap-bvb-card ap-bvb-card-a">
            <p class="ap-gear-card-title ap-bvb-card-title">Bracelet A<span class="ap-avb-equipped-badge"> (Currently Equipped)</span></p>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Spec Stat</label>
              <span class="ap-brace-warn-icon ap-bvb-spec-warn" title="Recommended to keep Specialization at 83 or higher on RE for CDR." hidden>WARN</span>
              <span class="ap-brace-info-icon ap-bvb-spec-note" title="This only reflects Spec's damage share on RE - it doesn't capture CDR or orb gen." hidden>i</span>
              <input type="number" class="ap-bvb-a-spec" min="60" max="120" step="1" value="100" aria-label="Bracelet A Spec Stat">
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Basic Effect</label>
              <select class="ap-bvb-a-effect2-type" aria-label="Bracelet A Basic Effect Type">
                <option value="crit" selected>Crit Stat</option>
                <option value="main">Main Stat</option>
                <option value="none">None</option>
              </select>
              <input type="number" class="ap-bvb-a-crit" min="60" max="120" step="1" value="80" aria-label="Bracelet A Basic Effect Crit Stat">
              <input type="number" class="ap-bvb-a-effect2-mainstat" min="10000" max="16000" step="100" value="14000" title="Flat STR/DEX/INT granted by this bracelet's Basic Effect (10000-16000)." hidden aria-label="Bracelet A Basic Effect Main Stat">
            </div>
            <div class="ap-bvb-line-row">
              <select class="ap-bvb-a-line1-type ap-bvb-line-type" aria-label="Bracelet A Line 3 Type">
                <option value="none">— Line 3: None —</option>
                <option value="crit_rate_dual" selected>Crit Rate &amp; Crit Hit Dmg</option>
                <option value="crit_rate">Crit Rate</option>
                <option value="crit_dmg_dual">Crit Damage &amp; Crit Hit Dmg</option>
                <option value="crit_dmg">Crit Damage</option>
                <option value="damage_cd">Outgoing Damage &amp; CD +2%</option>
                <option value="outgoing_stagger">Outgoing Dmg &amp; Dmg to Staggered</option>
                <option value="outgoing">Outgoing Damage</option>
                <option value="add_a">Additional Damage</option>
                <option value="add_b">Additional Damage &amp; vs Demons</option>
                <option value="back_attack">Back Attack Damage</option>
                <option value="stat_main">STR/DEX/INT</option>
                <option value="wp_flat">Weapon Power</option>
                <option value="wp_onhit">On-Hit Weapon Power (stacking)</option>
                <option value="wp_periodic">Weapon Power + Periodic On-Hit</option>
                <option value="wp_hpgated">Weapon Power + &gt;50% HP On-Hit</option>
              </select>
              <select class="ap-bvb-a-line1-tier ap-bvb-line-tier" aria-label="Bracelet A Line 3 Tier">
                <option value="Low">Low</option>
                <option value="Mid" selected>Mid</option>
                <option value="High">High</option>
              </select>
              <input type="number" class="ap-bvb-a-line1-mainstat ap-bvb-line-mainstat" min="10000" max="16000" step="100" value="14000" title="Flat STR/DEX/INT granted by this line (10000-16000)." hidden aria-label="Bracelet A Line 3 Main Stat">
            </div>
            <div class="ap-bvb-line-row">
              <select class="ap-bvb-a-line2-type ap-bvb-line-type" aria-label="Bracelet A Line 4 Type">
                <option value="none">— Line 4: None —</option>
                <option value="crit_rate_dual">Crit Rate &amp; Crit Hit Dmg</option>
                <option value="crit_rate">Crit Rate</option>
                <option value="crit_dmg_dual" selected>Crit Damage &amp; Crit Hit Dmg</option>
                <option value="crit_dmg">Crit Damage</option>
                <option value="damage_cd">Outgoing Damage &amp; CD +2%</option>
                <option value="outgoing_stagger">Outgoing Dmg &amp; Dmg to Staggered</option>
                <option value="outgoing">Outgoing Damage</option>
                <option value="add_a">Additional Damage</option>
                <option value="add_b">Additional Damage &amp; vs Demons</option>
                <option value="back_attack">Back Attack Damage</option>
                <option value="stat_main">STR/DEX/INT</option>
                <option value="wp_flat">Weapon Power</option>
                <option value="wp_onhit">On-Hit Weapon Power (stacking)</option>
                <option value="wp_periodic">Weapon Power + Periodic On-Hit</option>
                <option value="wp_hpgated">Weapon Power + &gt;50% HP On-Hit</option>
              </select>
              <select class="ap-bvb-a-line2-tier ap-bvb-line-tier" aria-label="Bracelet A Line 4 Tier">
                <option value="Low">Low</option>
                <option value="Mid" selected>Mid</option>
                <option value="High">High</option>
              </select>
              <input type="number" class="ap-bvb-a-line2-mainstat ap-bvb-line-mainstat" min="10000" max="16000" step="100" value="14000" title="Flat STR/DEX/INT granted by this line (10000-16000)." hidden aria-label="Bracelet A Line 4 Main Stat">
            </div>
            <div class="ap-bvb-line-row">
              <select class="ap-bvb-a-line3-type ap-bvb-line-type" aria-label="Bracelet A Line 5 Type">
                <option value="none">— Line 5: None —</option>
                <option value="crit_rate_dual">Crit Rate &amp; Crit Hit Dmg</option>
                <option value="crit_rate">Crit Rate</option>
                <option value="crit_dmg_dual">Crit Damage &amp; Crit Hit Dmg</option>
                <option value="crit_dmg">Crit Damage</option>
                <option value="damage_cd">Outgoing Damage &amp; CD +2%</option>
                <option value="outgoing_stagger">Outgoing Dmg &amp; Dmg to Staggered</option>
                <option value="outgoing">Outgoing Damage</option>
                <option value="add_a" selected>Additional Damage</option>
                <option value="add_b">Additional Damage &amp; vs Demons</option>
                <option value="back_attack">Back Attack Damage</option>
                <option value="stat_main">STR/DEX/INT</option>
                <option value="wp_flat">Weapon Power</option>
                <option value="wp_onhit">On-Hit Weapon Power (stacking)</option>
                <option value="wp_periodic">Weapon Power + Periodic On-Hit</option>
                <option value="wp_hpgated">Weapon Power + &gt;50% HP On-Hit</option>
              </select>
              <select class="ap-bvb-a-line3-tier ap-bvb-line-tier" aria-label="Bracelet A Line 5 Tier">
                <option value="Low">Low</option>
                <option value="Mid" selected>Mid</option>
                <option value="High">High</option>
              </select>
              <input type="number" class="ap-bvb-a-line3-mainstat ap-bvb-line-mainstat" min="10000" max="16000" step="100" value="14000" title="Flat STR/DEX/INT granted by this line (10000-16000)." hidden aria-label="Bracelet A Line 5 Main Stat">
            </div>
            <div class="ap-bvb-results">
              <div class="ap-stat-card-row"><span class="ap-summary-label">Best Keystone</span><span class="ap-bvb-keystone ap-summary-value">—</span></div>
              <div class="ap-stat-card-row"><span class="ap-summary-label">vs No Bracelet</span><span class="ap-bvb-vs-none ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Keystone Lines</span><span class="ap-bvb-other-wrap"><label class="ap-bvb-inline-check ap-bvb-a-demons-wrap" title="Include the vs Demon/Archdemon portion of the Additional Damage &amp; vs Demon/Archdemon line - unchecked values only its Additional Damage portion." hidden><input type="checkbox" class="ap-bvb-a-demons"> vs Demons</label><span class="ap-bvb-grid ap-summary-value">—</span></span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Spec Stat</span><span class="ap-bvb-spec-val ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Other Lines</span><span class="ap-bvb-other-wrap"><label class="ap-bvb-inline-check ap-bvb-a-cdest-wrap" title="Estimate the +2% Cooldown line's penalty into its value - unchecked uses its raw stated Outgoing Damage % instead." hidden><input type="checkbox" class="ap-bvb-a-cdest"> +CD Estimate</label><span class="ap-bvb-flat ap-summary-value">—</span></span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">WP/AP Lines</span><span class="ap-bvb-wp ap-summary-value">—</span></div>
            </div>
          </div>

          <div class="ap-bvb-card ap-bvb-card-b">
            <p class="ap-gear-card-title ap-bvb-card-title">Bracelet B<span class="ap-avb-equipped-badge"> (Candidate)</span></p>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Spec Stat</label>
              <span class="ap-brace-warn-icon ap-bvb-spec-warn" title="Recommended to keep Specialization at 83 or higher on RE for CDR." hidden>WARN</span>
              <span class="ap-brace-info-icon ap-bvb-spec-note" title="This only reflects Spec's damage share on RE - it doesn't capture CDR or orb gen." hidden>i</span>
              <input type="number" class="ap-bvb-b-spec" min="60" max="120" step="1" value="80" aria-label="Bracelet B Spec Stat">
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Basic Effect</label>
              <select class="ap-bvb-b-effect2-type" aria-label="Bracelet B Basic Effect Type">
                <option value="crit" selected>Crit Stat</option>
                <option value="main">Main Stat</option>
                <option value="none">None</option>
              </select>
              <input type="number" class="ap-bvb-b-crit" min="60" max="120" step="1" value="100" aria-label="Bracelet B Basic Effect Crit Stat">
              <input type="number" class="ap-bvb-b-effect2-mainstat" min="10000" max="16000" step="100" value="14000" title="Flat STR/DEX/INT granted by this bracelet's Basic Effect (10000-16000)." hidden aria-label="Bracelet B Basic Effect Main Stat">
            </div>
            <div class="ap-bvb-line-row">
              <select class="ap-bvb-b-line1-type ap-bvb-line-type" aria-label="Bracelet B Line 3 Type">
                <option value="none">— Line 3: None —</option>
                <option value="crit_rate_dual">Crit Rate &amp; Crit Hit Dmg</option>
                <option value="crit_rate" selected>Crit Rate</option>
                <option value="crit_dmg_dual">Crit Damage &amp; Crit Hit Dmg</option>
                <option value="crit_dmg">Crit Damage</option>
                <option value="damage_cd">Outgoing Damage &amp; CD +2%</option>
                <option value="outgoing_stagger">Outgoing Dmg &amp; Dmg to Staggered</option>
                <option value="outgoing">Outgoing Damage</option>
                <option value="add_a">Additional Damage</option>
                <option value="add_b">Additional Damage &amp; vs Demons</option>
                <option value="back_attack">Back Attack Damage</option>
                <option value="stat_main">STR/DEX/INT</option>
                <option value="wp_flat">Weapon Power</option>
                <option value="wp_onhit">On-Hit Weapon Power (stacking)</option>
                <option value="wp_periodic">Weapon Power + Periodic On-Hit</option>
                <option value="wp_hpgated">Weapon Power + &gt;50% HP On-Hit</option>
              </select>
              <select class="ap-bvb-b-line1-tier ap-bvb-line-tier" aria-label="Bracelet B Line 3 Tier">
                <option value="Low">Low</option>
                <option value="Mid" selected>Mid</option>
                <option value="High">High</option>
              </select>
              <input type="number" class="ap-bvb-b-line1-mainstat ap-bvb-line-mainstat" min="10000" max="16000" step="100" value="14000" title="Flat STR/DEX/INT granted by this line (10000-16000)." hidden aria-label="Bracelet B Line 3 Main Stat">
            </div>
            <div class="ap-bvb-line-row">
              <select class="ap-bvb-b-line2-type ap-bvb-line-type" aria-label="Bracelet B Line 4 Type">
                <option value="none">— Line 4: None —</option>
                <option value="crit_rate_dual">Crit Rate &amp; Crit Hit Dmg</option>
                <option value="crit_rate">Crit Rate</option>
                <option value="crit_dmg_dual">Crit Damage &amp; Crit Hit Dmg</option>
                <option value="crit_dmg" selected>Crit Damage</option>
                <option value="damage_cd">Outgoing Damage &amp; CD +2%</option>
                <option value="outgoing_stagger">Outgoing Dmg &amp; Dmg to Staggered</option>
                <option value="outgoing">Outgoing Damage</option>
                <option value="add_a">Additional Damage</option>
                <option value="add_b">Additional Damage &amp; vs Demons</option>
                <option value="back_attack">Back Attack Damage</option>
                <option value="stat_main">STR/DEX/INT</option>
                <option value="wp_flat">Weapon Power</option>
                <option value="wp_onhit">On-Hit Weapon Power (stacking)</option>
                <option value="wp_periodic">Weapon Power + Periodic On-Hit</option>
                <option value="wp_hpgated">Weapon Power + &gt;50% HP On-Hit</option>
              </select>
              <select class="ap-bvb-b-line2-tier ap-bvb-line-tier" aria-label="Bracelet B Line 4 Tier">
                <option value="Low">Low</option>
                <option value="Mid" selected>Mid</option>
                <option value="High">High</option>
              </select>
              <input type="number" class="ap-bvb-b-line2-mainstat ap-bvb-line-mainstat" min="10000" max="16000" step="100" value="14000" title="Flat STR/DEX/INT granted by this line (10000-16000)." hidden aria-label="Bracelet B Line 4 Main Stat">
            </div>
            <div class="ap-bvb-line-row">
              <select class="ap-bvb-b-line3-type ap-bvb-line-type" aria-label="Bracelet B Line 5 Type">
                <option value="none">— Line 5: None —</option>
                <option value="crit_rate_dual">Crit Rate &amp; Crit Hit Dmg</option>
                <option value="crit_rate">Crit Rate</option>
                <option value="crit_dmg_dual">Crit Damage &amp; Crit Hit Dmg</option>
                <option value="crit_dmg">Crit Damage</option>
                <option value="damage_cd" selected>Outgoing Damage &amp; CD +2%</option>
                <option value="outgoing_stagger">Outgoing Dmg &amp; Dmg to Staggered</option>
                <option value="outgoing">Outgoing Damage</option>
                <option value="add_a">Additional Damage</option>
                <option value="add_b">Additional Damage &amp; vs Demons</option>
                <option value="back_attack">Back Attack Damage</option>
                <option value="stat_main">STR/DEX/INT</option>
                <option value="wp_flat">Weapon Power</option>
                <option value="wp_onhit">On-Hit Weapon Power (stacking)</option>
                <option value="wp_periodic">Weapon Power + Periodic On-Hit</option>
                <option value="wp_hpgated">Weapon Power + &gt;50% HP On-Hit</option>
              </select>
              <select class="ap-bvb-b-line3-tier ap-bvb-line-tier" aria-label="Bracelet B Line 5 Tier">
                <option value="Low">Low</option>
                <option value="Mid" selected>Mid</option>
                <option value="High">High</option>
              </select>
              <input type="number" class="ap-bvb-b-line3-mainstat ap-bvb-line-mainstat" min="10000" max="16000" step="100" value="14000" title="Flat STR/DEX/INT granted by this line (10000-16000)." hidden aria-label="Bracelet B Line 5 Main Stat">
            </div>
            <div class="ap-bvb-results">
              <div class="ap-stat-card-row"><span class="ap-summary-label">Best Keystone</span><span class="ap-bvb-keystone ap-summary-value">—</span></div>
              <div class="ap-stat-card-row"><span class="ap-summary-label">vs No Bracelet</span><span class="ap-bvb-vs-none ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Keystone Lines</span><span class="ap-bvb-other-wrap"><label class="ap-bvb-inline-check ap-bvb-b-demons-wrap" title="Include the vs Demon/Archdemon portion of the Additional Damage &amp; vs Demon/Archdemon line - unchecked values only its Additional Damage portion." hidden><input type="checkbox" class="ap-bvb-b-demons"> vs Demons</label><span class="ap-bvb-grid ap-summary-value">—</span></span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Spec Stat</span><span class="ap-bvb-spec-val ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Other Lines</span><span class="ap-bvb-other-wrap"><label class="ap-bvb-inline-check ap-bvb-b-cdest-wrap" title="Estimate the +2% Cooldown line's penalty into its value - unchecked uses its raw stated Outgoing Damage % instead." hidden><input type="checkbox" class="ap-bvb-b-cdest"> +CD Estimate</label><span class="ap-bvb-flat ap-summary-value">—</span></span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">WP/AP Lines</span><span class="ap-bvb-wp ap-summary-value">—</span></div>
            </div>
          </div>
        </div>

        <div class="ap-bvb-summary">
          <p class="ap-bvb-neither">Running neither: <span class="ap-bvb-no-bracelet-keystone">—</span></p>
          <p class="ap-bvb-diff-wrap"><span class="ap-bvb-diff">—</span></p>
          <p class="ap-brace-compare-aside-note ap-bvb-keystone-note" hidden>Bracelet A and B land on different best keystones - the comparison above already accounts for that.</p>
        </div>
      </div>
    </details>
  </div>
</details>

<!-- Engraving Comparison: values Deathblade's 3 always-on core engravings
     (Grudge, Ambush Master, Adrenaline) plus a competing pool it searches
     every 2-slot pairing from: Raid Captain/Keen Blunt Weapon/Cursed Doll
     for RE, or those 3 plus Mass Increase for Surge (Mass Increase's
     Attack Speed drawback is Surge-only/unmodeled, so it's never in RE's
     pool) - both specs pick 2 of their own pool, see
     computeEngravingComparison's own JS comment for the pool sizes.
     Adrenaline and Keen Blunt Weapon each get their OWN isolated Node
     selector here too (same as the other 5) rather than reading the Ark
     Passive section's live tracked value - this section is a sandbox, and
     silently reusing the live value would mean trying out a different
     level here for one of these two engravings was impossible without
     also editing your real tracked setup above. Their Ability Stone level
     works the same way: whichever of the 2 isolated Stone 1/2 rows below
     (if either) targets them - never the live tracked Stone select. Every
     field in this section was originally given NO id (class only) so
     nothing here would be saved/exported/reset-tracked - purely a
     sandbox for trying things out, per the reader's own request.
     EXCEPTION: the Raid Captain Variables card's fields (Maelstrom Uptime,
     Mana Food, Support: Artist/Valkyrie, Support: Paladin, Rage Rune,
     Vernese Wine) deliberately DO have ids now - unlike the rest of this
     sandbox, these represent the actual fight conditions the reader is
     playing under, not a hypothetical they're trying out, so losing them
     on every preset switch/reload was more annoying than useful. They
     ride the same generic id-based collectFieldData/applyFieldData path
     as every tracked field elsewhere on the page - no separate wiring
     needed, adding the id was sufficient. The core engravings' Node
     selectors, the competing-pool checkboxes, and the Ability Stone
     Stone 1/2 rows below remain id-less on purpose - those really are
     hypotheticals. -->
<details class="ap-engr-compare">
  <summary>
    <span class="ap-gear-summary-text"><span class="ap-gear-title">Engraving Comparison</span><span class="ap-gear-summary-desc">Best 2-slot engraving combo valued against your Best Setup</span></span>
  </summary>
  <div class="ap-brace-compare-body">
    <!-- Build toggle now lives once, docked at the top of .ap-calc, and
         stays reachable (sticky) while this section is open, so no echo
         copy is needed here. It doubles as the RE/Surge Playstyle
         indicator (the active chip's label and color already say RE vs
         Surge, so a separate "Playstyle: RE" line next to it would be
         redundant). -->

    <!-- Engravings (Core + Competing Pool merged into one card) and
         Raid Captain Variables as the two side-by-side cards, same visual
         language as the Character Data section's Weapon Power/Attack
         Power % cards above (.ap-gear-cards auto-fit grid of
         .ap-gear-card - title + border-left accent, see that section's
         own comment for why auto-fit beats a fixed 2-column grid here
         too). Core and Competing Pool are one card, paired with Raid
         Captain Variables as the section's other real "inputs" block (a
         separate card for 3 always-on rows read as less useful). The
         card has no sub-group headings: a heading for 3 rows that are
         never anything but on is redundant, and all 7 engravings
         (Grudge/Ambush Master/Adrenaline always-on, then Raid
         Captain/Keen Blunt Weapon/Cursed Doll/Mass Increase competing)
         list straight down. -->
    <div class="ap-gear-cards ap-gear-cards--equal">
      <div class="ap-gear-card ap-gear-card--engr-core">
        <p class="ap-gear-card-title">Engravings</p>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-engr-grudge-level"><span class="skill-mention" data-skill-id="grudge">Grudge</span></label>
          <select id="ap-engr-grudge-level" class="ap-engr-grudge-level">
            <option value="0 Nodes">0 Nodes</option>
            <option value="1 Nodes">1 Node</option>
            <option value="2 Nodes">2 Nodes</option>
            <option value="3 Nodes">3 Nodes</option>
            <option value="4 Nodes" selected>4 Nodes</option>
          </select>
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-engr-ambush-level"><span class="skill-mention" data-skill-id="ambushmaster">Ambush Master</span></label>
          <select id="ap-engr-ambush-level" class="ap-engr-ambush-level">
            <option value="0 Nodes">0 Nodes</option>
            <option value="1 Nodes">1 Node</option>
            <option value="2 Nodes">2 Nodes</option>
            <option value="3 Nodes">3 Nodes</option>
            <option value="4 Nodes" selected>4 Nodes</option>
          </select>
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-engr-adrenaline-level"><span class="skill-mention" data-skill-id="adrenaline">Adrenaline</span></label>
          <select id="ap-engr-adrenaline-level" class="ap-engr-adrenaline-level">
            <option value="0 Nodes">0 Nodes</option>
            <option value="1 Nodes">1 Node</option>
            <option value="2 Nodes">2 Nodes</option>
            <option value="3 Nodes">3 Nodes</option>
            <option value="4 Nodes" selected>4 Nodes</option>
          </select>
        </div>

        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-engr-rc-level"><span class="skill-mention" data-skill-id="raidcaptain">Raid Captain</span></label>
          <select id="ap-engr-rc-level" class="ap-engr-rc-level">
            <option value="0 Nodes">0 Nodes</option>
            <option value="1 Nodes">1 Node</option>
            <option value="2 Nodes">2 Nodes</option>
            <option value="3 Nodes">3 Nodes</option>
            <option value="4 Nodes" selected>4 Nodes</option>
          </select>
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-engr-kbw-level"><span class="skill-mention" data-skill-id="keenbluntweapon">Keen Blunt Weapon</span></label>
          <select id="ap-engr-kbw-level" class="ap-engr-kbw-level">
            <option value="0 Nodes">0 Nodes</option>
            <option value="1 Nodes">1 Node</option>
            <option value="2 Nodes">2 Nodes</option>
            <option value="3 Nodes">3 Nodes</option>
            <option value="4 Nodes" selected>4 Nodes</option>
          </select>
        </div>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-engr-cd-level"><span class="skill-mention" data-skill-id="curseddoll">Cursed Doll</span></label>
          <select id="ap-engr-cd-level" class="ap-engr-cd-level">
            <option value="0 Nodes">0 Nodes</option>
            <option value="1 Nodes">1 Node</option>
            <option value="2 Nodes">2 Nodes</option>
            <option value="3 Nodes">3 Nodes</option>
            <option value="4 Nodes" selected>4 Nodes</option>
          </select>
        </div>
        <div class="ap-calc-field-row ap-engr-mi-row">
          <label class="ap-calc-field-label" for="ap-engr-mi-level"><span class="skill-mention" data-skill-id="massincrease">Mass Increase</span></label>
          <span class="ap-engr-controls">
          <input type="checkbox" class="ap-engr-mi-optin" checked aria-label="Include Mass Increase in the best-combo search" title="Its -10% Attack Speed drawback isn't modeled here - uncheck this if you'd rather leave it out of the best-combo search.">
          <select id="ap-engr-mi-level" class="ap-engr-mi-level" aria-label="Mass Increase Node Level">
            <option value="0 Nodes">0 Nodes</option>
            <option value="1 Nodes">1 Node</option>
            <option value="2 Nodes">2 Nodes</option>
            <option value="3 Nodes">3 Nodes</option>
            <option value="4 Nodes" selected>4 Nodes</option>
          </select>
          </span>
        </div>
      </div>

      <div class="ap-gear-card ap-gear-card--engr-variables">
        <p class="ap-gear-card-title">Raid Captain Variables</p>
        <div class="ap-calc-field-row">
          <label class="ap-calc-field-label" for="ap-engr-maelstrom-uptime" title="% of the fight Maelstrom's buffs are active as you attack the boss - a flat +12.8% Move Speed/Atk. Speed bonus.">Maelstrom Uptime %</label>
          <input type="number" id="ap-engr-maelstrom-uptime" class="ap-engr-maelstrom-uptime" min="0" max="100" step="1" value="85">
        </div>
        <div class="ap-calc-field-row ap-engr-manafood-row">
          <span class="ap-engr-food-label-group"><label class="ap-calc-field-label ap-engr-checkbox-label" for="ap-engr-manafood" title="Only accurate if the Main Stat input in Character Data doesn't already include Mana Food's Main Stat bonus."><span class="ap-engr-manafood-label">Mana Food</span></label><span class="ap-engr-food-tag" title="Only counts the Main Stat from Mana Food.">Main Stat</span></span>
          <span class="ap-engr-controls">
          <input type="checkbox" id="ap-engr-manafood" class="ap-engr-manafood" checked>
          <select id="ap-engr-manafood-amount" class="ap-engr-manafood-amount" aria-label="Mana Food Amount">
            <option value="6000" selected>6000 DEX</option>
            <option value="12000">12000 DEX</option>
          </select>
          <select class="ap-engr-food-mode" aria-label="Mana Food" title="No Mana Food is counted." hidden>
            <option value="none" selected>None</option>
            <option value="bleed">Mael Bleed</option>
            <option value="main">Main Stat</option>
          </select>
          <select class="ap-engr-food-mode-amount" aria-label="Mana Food Amount" hidden>
            <option value="6000" selected>6000 DEX</option>
            <option value="12000">12000 DEX</option>
          </select>
          <span class="ap-engr-food-store" hidden>
          <input type="checkbox" id="ap-engr-manafood-main" class="ap-engr-manafood-main">
          <select id="ap-engr-manafood-main-amount" class="ap-engr-manafood-main-amount" aria-label="Mana Food (Main Stat only) Amount">
            <option value="6000" selected>6000 DEX</option>
            <option value="12000">12000 DEX</option>
          </select>
          </span>
          </span>
        </div>
        <div class="ap-calc-field-row ap-engr-rage-rune-row">
          <label class="ap-calc-field-label ap-engr-checkbox-label" for="ap-engr-rage-rune" title="16% chance per skill cast for +16% Move Speed and +16% Atk. Speed for 6s.">Rage Rune on Surprise Attack</label>
          <input type="checkbox" id="ap-engr-rage-rune" class="ap-engr-rage-rune" checked>
        </div>
        <div class="ap-calc-field-row ap-engr-wine-row">
          <label class="ap-calc-field-label ap-engr-checkbox-label" for="ap-engr-wine" title="A consumable that adds +3% Move Speed.">Vernese Wine</label>
          <input type="checkbox" id="ap-engr-wine" class="ap-engr-wine" checked>
        </div>
        <div class="ap-calc-field-row ap-engr-support-av-row">
          <label class="ap-calc-field-label ap-engr-checkbox-label" for="ap-engr-support-av" title="A high-uptime, party-wide Move Speed buff from an Artist or Valkyrie's Identity.">Support: Artist/Valkyrie</label>
          <input type="checkbox" id="ap-engr-support-av" class="ap-engr-support-av">
        </div>
        <div class="ap-calc-field-row ap-engr-support-paladin-row">
          <label class="ap-calc-field-label ap-engr-checkbox-label" for="ap-engr-support-paladin" title="A low-uptime, party-wide Move Speed buff from a Paladin's skills.">Support: Paladin</label>
          <input type="checkbox" id="ap-engr-support-paladin" class="ap-engr-support-paladin">
        </div>
        <p class="ap-brace-compare-footer-note ap-engr-ms-readout">Raid Captain Efficiency: —</p>
        <p class="ap-brace-compare-footer-note ap-engr-manafood-note">—</p>
      </div>
    </div>

    <!-- Stone 1 and Stone 2 share a single row, titled just "Ability
         Stone" (a longer title would force Stone 1 onto a line by
         itself). It is the footer bar of the .ap-engr-contrib-panel that
         also holds the contribution table (one card, see extra.css), and
         sits outside the table's sideways scroller so it never scrolls
         with the table. Since "Ability Stone" as a title already says what
         both slots are, their labels are just "1"/"2" (the tooltips still
         spell out "Ability Stone's first/second slot" in full).
         .ap-engr-stone-groups wraps the 2 label+pair units (see
         .ap-engr-stone-label-group below) so the row's own space-between
         only ever sees 2 children - title on the left, both stones together
         on the right - instead of spreading 3 children (title, Stone 1,
         Stone 2) evenly apart. See extra.css's own comment chain on
         .ap-engr-stone-row--foot / .ap-engr-stone-groups for the responsive
         fallback once both stones plus their selects do not fit next to
         the title on one line. -->
    <div class="ap-engr-contrib-panel">
    <div class="ap-acc-table-scroll ap-engr-contrib-wrap">
      <table class="ap-brace-compare-table ap-engr-contrib-table">
        <thead>
          <tr>
            <th class="ap-brace-th-label">Engraving</th>
            <th>DPS Contribution</th>
            <th>Stone Lv.1</th>
            <th>Stone Lv.2</th>
            <th>Stone Lv.3</th>
            <th>Stone Lv.4</th>
          </tr>
        </thead>
        <tbody class="ap-engr-contrib-rows"></tbody>
      </table>
    </div>
    <div class="ap-calc-field-row ap-engr-stone-row ap-engr-stone-row--foot">
      <p class="ap-acc-panel-title ap-engr-contrib-title">Ability Stone</p>
      <span class="ap-engr-stone-groups">
        <span class="ap-engr-stone-label-group">
          <label class="ap-calc-field-label" title="Pick which engraving your Ability Stone's first slot boosts, then that slot's level.">1</label>
          <span class="ap-engr-stone-pair">
            <select class="ap-engr-stone1-target" aria-label="Ability Stone Slot 1 Engraving">
              <option value="None" selected>None</option>
              <option value="grudge">Grudge</option>
              <option value="ambush">Ambush Master</option>
              <option value="adrenaline">Adrenaline</option>
              <option value="kbw">Keen Blunt Weapon</option>
              <option value="rc">Raid Captain</option>
              <option value="cd">Cursed Doll</option>
              <option value="mi">Mass Increase</option>
            </select>
            <select class="ap-engr-stone1-level" aria-label="Ability Stone Slot 1 Level">
              <option value="0 Lv." selected>Lv. 0</option>
              <option value="1 Lv.">Lv. 1</option>
              <option value="2 Lv.">Lv. 2</option>
              <option value="3 Lv.">Lv. 3</option>
              <option value="4 Lv.">Lv. 4</option>
            </select>
          </span>
        </span>
        <span class="ap-engr-stone-label-group">
          <label class="ap-calc-field-label" title="Pick which engraving your Ability Stone's second slot boosts, then that slot's level.">2</label>
          <span class="ap-engr-stone-pair">
            <select class="ap-engr-stone2-target" aria-label="Ability Stone Slot 2 Engraving">
              <option value="None" selected>None</option>
              <option value="grudge">Grudge</option>
              <option value="ambush">Ambush Master</option>
              <option value="adrenaline">Adrenaline</option>
              <option value="kbw">Keen Blunt Weapon</option>
              <option value="rc">Raid Captain</option>
              <option value="cd">Cursed Doll</option>
              <option value="mi">Mass Increase</option>
            </select>
            <select class="ap-engr-stone2-level" aria-label="Ability Stone Slot 2 Level">
              <option value="0 Lv." selected>Lv. 0</option>
              <option value="1 Lv.">Lv. 1</option>
              <option value="2 Lv.">Lv. 2</option>
              <option value="3 Lv.">Lv. 3</option>
              <option value="4 Lv.">Lv. 4</option>
            </select>
          </span>
        </span>
      </span>
    </div>
    </div>

    <div class="ap-bvb-cards ap-engr-best-panel">
      <div class="ap-bvb-card ap-bvb-card--best">
        <p class="ap-gear-card-title ap-bvb-card-title">Best Combo<span class="ap-brace-info-icon ap-engr-best-combo-food-icon" role="img" aria-label="Ranked for the selected food only. See Overall Best Setup below." title="Ranked for the selected food only. See Overall Best Setup below.">i</span></p>
        <div class="ap-stat-card-row"><span class="ap-summary-label">Combo</span><span class="ap-engr-best-combo ap-summary-value">—</span></div>
        <div class="ap-stat-card-row"><span class="ap-summary-label">Best Keystone</span><span class="ap-engr-best-keystone ap-summary-value">—</span></div>
        <div class="ap-stat-card-row"><span class="ap-summary-label">vs Runner-Up</span><span class="ap-engr-best-vs-runnerup ap-summary-value">—</span></div>
        <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Competing Engraving Bonus</span><span class="ap-engr-best-engr-gain ap-summary-value">—</span></div>
        <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Ability Stone Engraving Bonus</span><span class="ap-engr-best-stone-engr-gain ap-summary-value">—</span></div>
        <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Ability Stone Base AP<span class="ap-brace-info-icon" role="img" aria-label="Only applies once Stone 1 + Stone 2 add up to Lv.5 or higher combined. The stone's +1.5% Base AP adds on top of your gem Base AP, so the damage gain is smaller than 1.5%, and the Support's share of Attack Power lowers it further." title="Only applies once Stone 1 + Stone 2 add up to Lv.5 or higher combined. The stone's +1.5% Base AP adds on top of your gem Base AP, so the damage gain is smaller than 1.5%, and the Support's share of Attack Power lowers it further.">i</span></span><span class="ap-engr-best-stone-ap ap-summary-value">—</span></div>
      </div>
      <div class="ap-bvb-card">
        <p class="ap-gear-card-title ap-bvb-card-title">Runner-Up</p>
        <div class="ap-stat-card-row"><span class="ap-summary-label">Combo</span><span class="ap-engr-runnerup-combo ap-summary-value">—</span></div>
        <div class="ap-stat-card-row"><span class="ap-summary-label">Best Keystone</span><span class="ap-engr-runnerup-keystone ap-summary-value">—</span></div>
        <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Competing Engraving Bonus</span><span class="ap-engr-runnerup-engr-gain ap-summary-value">—</span></div>
        <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Ability Stone Engraving Bonus</span><span class="ap-engr-runnerup-stone-engr-gain ap-summary-value">—</span></div>
        <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Ability Stone Base AP<span class="ap-brace-info-icon" role="img" aria-label="Only applies once Stone 1 + Stone 2 add up to Lv.5 or higher combined. The stone's +1.5% Base AP adds on top of your gem Base AP, so the damage gain is smaller than 1.5%, and the Support's share of Attack Power lowers it further." title="Only applies once Stone 1 + Stone 2 add up to Lv.5 or higher combined. The stone's +1.5% Base AP adds on top of your gem Base AP, so the damage gain is smaller than 1.5%, and the Support's share of Attack Power lowers it further.">i</span></span><span class="ap-engr-runnerup-stone-ap ap-summary-value">—</span></div>
      </div>
    </div>
    <!-- Answers the OTHER question Best Combo above doesn't: not "best
         combo for the food I have selected" but "best complete combo+food
         setup if I'm free to choose both" - see
         computeOverallBestEngravingSetup's own comment for the full
         methodology. Surge only (RE has no Wine/Mana Food combat choice
         to compare), hidden via display:none by renderEngravingComparison
         otherwise. -->
    <p class="ap-brace-compare-footer-note ap-engr-overall-best-note">—</p>

    <!-- Setup A vs. Setup B: compares two WHOLE named engraving loadouts
         (which 2 competing engravings, their Node levels, and where each
         side's own 2 Ability Stones sit) against each other and against
         running neither - the "name two specific configs and compare"
         counterpart to the best-combo search above, same relationship
         Bracelet vs. Bracelet has to Bracelet Comparison. Nested INSIDE
         Engraving Comparison (collapsed by default, at the bottom) for
         the same reason Bracelet vs. Bracelet is nested where it is: it's
         a continuation of this section's own inputs (Grudge/Ambush/
         Adrenaline and the whole Raid Captain Variables block are shared, not
         re-asked), not a standalone question. See
         computeEngravingSetupComparison's own JS comment for the full
         methodology. -->
    <details class="ap-esvs">
      <summary>
        <span class="ap-gear-summary-text"><span class="ap-gear-title">Setup A vs. Setup B</span><span class="ap-gear-summary-desc">Two loadouts compared, using the Core Engravings and Raid Captain Variables above</span></span>
      </summary>
      <div class="ap-brace-compare-body">
        <div class="ap-esvs-cards">
          <div class="ap-esvs-card ap-esvs-card-a">
            <p class="ap-gear-card-title ap-esvs-card-title">Setup A</p>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Option 1</label>
              <select class="ap-esvs-a-slot1-type" aria-label="Setup A Option 1 Engraving">
                <option value="none" selected>None</option>
                <option value="rc">Raid Captain</option>
                <option value="kbw">Keen Blunt Weapon</option>
                <option value="cd">Cursed Doll</option>
                <option value="mi">Mass Increase</option>
              </select>
              <select class="ap-esvs-a-slot1-level" aria-label="Setup A Option 1 Node Level">
                <option value="0 Nodes">0 Nodes</option>
                <option value="1 Nodes">1 Node</option>
                <option value="2 Nodes">2 Nodes</option>
                <option value="3 Nodes">3 Nodes</option>
                <option value="4 Nodes" selected>4 Nodes</option>
              </select>
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Option 2</label>
              <select class="ap-esvs-a-slot2-type" aria-label="Setup A Option 2 Engraving">
                <option value="none" selected>None</option>
                <option value="rc">Raid Captain</option>
                <option value="kbw">Keen Blunt Weapon</option>
                <option value="cd">Cursed Doll</option>
                <option value="mi">Mass Increase</option>
              </select>
              <select class="ap-esvs-a-slot2-level" aria-label="Setup A Option 2 Node Level">
                <option value="0 Nodes">0 Nodes</option>
                <option value="1 Nodes">1 Node</option>
                <option value="2 Nodes">2 Nodes</option>
                <option value="3 Nodes">3 Nodes</option>
                <option value="4 Nodes" selected>4 Nodes</option>
              </select>
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Stone 1</label>
              <select class="ap-esvs-a-stone1-target" aria-label="Setup A Ability Stone Slot 1 Engraving">
                <option value="None" selected>None</option>
                <option value="grudge">Grudge</option>
                <option value="ambush">Ambush Master</option>
                <option value="adrenaline">Adrenaline</option>
                <option value="kbw">Keen Blunt Weapon</option>
                <option value="rc">Raid Captain</option>
                <option value="cd">Cursed Doll</option>
                <option value="mi">Mass Increase</option>
              </select>
              <select class="ap-esvs-a-stone1-level" aria-label="Setup A Ability Stone Slot 1 Level">
                <option value="0 Lv." selected>Lv. 0</option>
                <option value="1 Lv.">Lv. 1</option>
                <option value="2 Lv.">Lv. 2</option>
                <option value="3 Lv.">Lv. 3</option>
                <option value="4 Lv.">Lv. 4</option>
              </select>
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Stone 2</label>
              <select class="ap-esvs-a-stone2-target" aria-label="Setup A Ability Stone Slot 2 Engraving">
                <option value="None" selected>None</option>
                <option value="grudge">Grudge</option>
                <option value="ambush">Ambush Master</option>
                <option value="adrenaline">Adrenaline</option>
                <option value="kbw">Keen Blunt Weapon</option>
                <option value="rc">Raid Captain</option>
                <option value="cd">Cursed Doll</option>
                <option value="mi">Mass Increase</option>
              </select>
              <select class="ap-esvs-a-stone2-level" aria-label="Setup A Ability Stone Slot 2 Level">
                <option value="0 Lv." selected>Lv. 0</option>
                <option value="1 Lv.">Lv. 1</option>
                <option value="2 Lv.">Lv. 2</option>
                <option value="3 Lv.">Lv. 3</option>
                <option value="4 Lv.">Lv. 4</option>
              </select>
            </div>
            <div class="ap-esvs-results">
              <div class="ap-stat-card-row"><span class="ap-summary-label">Best Keystone</span><span class="ap-esvs-a-keystone ap-summary-value">—</span></div>
              <div class="ap-stat-card-row"><span class="ap-summary-label">vs No Setup</span><span class="ap-esvs-a-vs-none ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Competing Engraving Bonus</span><span class="ap-esvs-a-engr-gain ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Ability Stone Engraving Bonus</span><span class="ap-esvs-a-stone-engr-gain ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Ability Stone Base AP<span class="ap-brace-info-icon" role="img" aria-label="Only applies once Stone 1 + Stone 2 add up to Lv.5 or higher combined. The stone's +1.5% Base AP adds on top of your gem Base AP, so the damage gain is smaller than 1.5%, and the Support's share of Attack Power lowers it further." title="Only applies once Stone 1 + Stone 2 add up to Lv.5 or higher combined. The stone's +1.5% Base AP adds on top of your gem Base AP, so the damage gain is smaller than 1.5%, and the Support's share of Attack Power lowers it further.">i</span></span><span class="ap-esvs-a-stone-ap ap-summary-value">—</span></div>
            </div>
          </div>

          <div class="ap-esvs-card ap-esvs-card-b">
            <p class="ap-gear-card-title ap-esvs-card-title">Setup B</p>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Option 1</label>
              <select class="ap-esvs-b-slot1-type" aria-label="Setup B Option 1 Engraving">
                <option value="none" selected>None</option>
                <option value="rc">Raid Captain</option>
                <option value="kbw">Keen Blunt Weapon</option>
                <option value="cd">Cursed Doll</option>
                <option value="mi">Mass Increase</option>
              </select>
              <select class="ap-esvs-b-slot1-level" aria-label="Setup B Option 1 Node Level">
                <option value="0 Nodes">0 Nodes</option>
                <option value="1 Nodes">1 Node</option>
                <option value="2 Nodes">2 Nodes</option>
                <option value="3 Nodes">3 Nodes</option>
                <option value="4 Nodes" selected>4 Nodes</option>
              </select>
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Option 2</label>
              <select class="ap-esvs-b-slot2-type" aria-label="Setup B Option 2 Engraving">
                <option value="none" selected>None</option>
                <option value="rc">Raid Captain</option>
                <option value="kbw">Keen Blunt Weapon</option>
                <option value="cd">Cursed Doll</option>
                <option value="mi">Mass Increase</option>
              </select>
              <select class="ap-esvs-b-slot2-level" aria-label="Setup B Option 2 Node Level">
                <option value="0 Nodes">0 Nodes</option>
                <option value="1 Nodes">1 Node</option>
                <option value="2 Nodes">2 Nodes</option>
                <option value="3 Nodes">3 Nodes</option>
                <option value="4 Nodes" selected>4 Nodes</option>
              </select>
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Stone 1</label>
              <select class="ap-esvs-b-stone1-target" aria-label="Setup B Ability Stone Slot 1 Engraving">
                <option value="None" selected>None</option>
                <option value="grudge">Grudge</option>
                <option value="ambush">Ambush Master</option>
                <option value="adrenaline">Adrenaline</option>
                <option value="kbw">Keen Blunt Weapon</option>
                <option value="rc">Raid Captain</option>
                <option value="cd">Cursed Doll</option>
                <option value="mi">Mass Increase</option>
              </select>
              <select class="ap-esvs-b-stone1-level" aria-label="Setup B Ability Stone Slot 1 Level">
                <option value="0 Lv." selected>Lv. 0</option>
                <option value="1 Lv.">Lv. 1</option>
                <option value="2 Lv.">Lv. 2</option>
                <option value="3 Lv.">Lv. 3</option>
                <option value="4 Lv.">Lv. 4</option>
              </select>
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label">Stone 2</label>
              <select class="ap-esvs-b-stone2-target" aria-label="Setup B Ability Stone Slot 2 Engraving">
                <option value="None" selected>None</option>
                <option value="grudge">Grudge</option>
                <option value="ambush">Ambush Master</option>
                <option value="adrenaline">Adrenaline</option>
                <option value="kbw">Keen Blunt Weapon</option>
                <option value="rc">Raid Captain</option>
                <option value="cd">Cursed Doll</option>
                <option value="mi">Mass Increase</option>
              </select>
              <select class="ap-esvs-b-stone2-level" aria-label="Setup B Ability Stone Slot 2 Level">
                <option value="0 Lv." selected>Lv. 0</option>
                <option value="1 Lv.">Lv. 1</option>
                <option value="2 Lv.">Lv. 2</option>
                <option value="3 Lv.">Lv. 3</option>
                <option value="4 Lv.">Lv. 4</option>
              </select>
            </div>
            <div class="ap-esvs-results">
              <div class="ap-stat-card-row"><span class="ap-summary-label">Best Keystone</span><span class="ap-esvs-b-keystone ap-summary-value">—</span></div>
              <div class="ap-stat-card-row"><span class="ap-summary-label">vs No Setup</span><span class="ap-esvs-b-vs-none ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Competing Engraving Bonus</span><span class="ap-esvs-b-engr-gain ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Ability Stone Engraving Bonus</span><span class="ap-esvs-b-stone-engr-gain ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-bvb-breakdown-row"><span class="ap-summary-label">Ability Stone Base AP<span class="ap-brace-info-icon" role="img" aria-label="Only applies once Stone 1 + Stone 2 add up to Lv.5 or higher combined. The stone's +1.5% Base AP adds on top of your gem Base AP, so the damage gain is smaller than 1.5%, and the Support's share of Attack Power lowers it further." title="Only applies once Stone 1 + Stone 2 add up to Lv.5 or higher combined. The stone's +1.5% Base AP adds on top of your gem Base AP, so the damage gain is smaller than 1.5%, and the Support's share of Attack Power lowers it further.">i</span></span><span class="ap-esvs-b-stone-ap ap-summary-value">—</span></div>
            </div>
          </div>
        </div>
        <div class="ap-esvs-summary">
          <p class="ap-esvs-neither">Running neither: <span class="ap-esvs-no-setup-keystone">—</span></p>
          <p class="ap-esvs-diff-wrap"><span class="ap-esvs-diff">—</span><span class="ap-brace-info-icon ap-esvs-food-icon" role="img" aria-label="Uses whichever food is currently selected. If either setup includes Raid Captain, switching food can change the winner here too - see the Overall Best Setup below." title="Uses whichever food is currently selected. If either setup includes Raid Captain, switching food can change the winner here too - see the Overall Best Setup below.">i</span></p>
          <p class="ap-brace-compare-aside-note ap-esvs-keystone-note" hidden>Setup A and B land on different best keystones - the comparison above already accounts for that.</p>
          <!-- See computeOverallBestEngravingSetupAB's own JS comment -
               aVsB above locks both sides to whichever food is currently
               selected; this instead lets each named setup pick its own
               best food before comparing, so it can point to a different
               setup/food combination than the pill above. Surge only,
               same display:none gate as the Best Combo panel's own
               Overall Best Setup note. -->
          <p class="ap-brace-compare-footer-note ap-esvs-overall-best-note">—</p>
        </div>
      </div>
    </details>
  </div>
</details>

<!-- Accessory Line Comparison: same idea and methodology as Bracelet Line
     Comparison above (see computeAccessoryComparison's own JS comment for
     the full breakdown), split into the 3 accessory slot shapes plus one
     "Any Accessory Slot" group for lines any of the 5 pieces can roll.
     Necklace/Rings value a candidate against your current Necklace/Ring
     selections above (each panel resets only that slot's own tracked
     value first); Earrings and Any Accessory Slot instead read the
     shared Gearing section above, same as Bracelet's own 5 WP/AP rows,
     and are hidden the same way until Weapon Power/Main Stat are filled
     in. Each panel is its own compact table so the four slot shapes stay
     visually distinct instead of one long undifferentiated list. Line
     Comparison values are computed against your actual current gear as
     configured elsewhere on this page - not a "slot reset to nothing"
     baseline (that's a real difference from the Bracelet panel above;
     see computeAccessoryComparison's own comment for why). Necklace/
     Earrings/Rings additionally show the sheet's own 6 combo columns
     (LL/ML/MM/HL/HM/HH) for their pair of lines rolled together; Any
     Accessory Slot doesn't, matching the sheet's own reasoning (a
     universal line can land on any of 5 pieces, so a full combo set
     would be enormous without being any more useful to look at). -->
<details class="ap-acc-compare">
  <summary>
    <span class="ap-gear-summary-text"><span class="ap-gear-title">Accessory Comparison</span><span class="ap-gear-summary-desc">Each necklace, earring and ring line valued on its own against your Best Setup</span></span>
  </summary>
  <div class="ap-brace-compare-body">
    <!-- Build toggle now lives once, docked at the top of .ap-calc and
         sticky while this section is open - see Bracelet Comparison's
         own comment for why there is no echo copy here. -->

    <div class="ap-acc-panel ap-acc-necklace-panel">
      <p class="ap-acc-panel-title">Necklace</p>
      <div class="ap-acc-table-scroll">
      <table class="ap-brace-compare-table ap-acc-combo-table">
        <thead>
          <tr>
            <th class="ap-brace-th-label">Line</th>
            <th class="ap-brace-th-low">Low</th>
            <th class="ap-brace-th-mid">Mid</th>
            <th class="ap-brace-th-high">High</th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-low">L</span><span class="ap-brace-label-low">L</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-low">M</span><span class="ap-brace-label-low">L</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-low">M</span><span class="ap-brace-label-low">M</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-mid">H</span><span class="ap-brace-label-mid">L</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-mid">H</span><span class="ap-brace-label-mid">M</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-high">H</span><span class="ap-brace-label-high">H</span></th>
          </tr>
        </thead>
        <tbody class="ap-acc-necklace-rows"></tbody>
      </table>
      </div>
    </div>

    <div class="ap-acc-panel ap-acc-earrings-panel">
      <p class="ap-acc-panel-title">Earrings</p>
      <div class="ap-acc-table-scroll">
      <table class="ap-brace-compare-table ap-acc-combo-table">
        <thead>
          <tr>
            <th class="ap-brace-th-label">Line</th>
            <th class="ap-brace-th-low">Low</th>
            <th class="ap-brace-th-mid">Mid</th>
            <th class="ap-brace-th-high">High</th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-low">L</span><span class="ap-brace-label-low">L</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-low">M</span><span class="ap-brace-label-low">L</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-low">M</span><span class="ap-brace-label-low">M</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-mid">H</span><span class="ap-brace-label-mid">L</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-mid">H</span><span class="ap-brace-label-mid">M</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-high">H</span><span class="ap-brace-label-high">H</span></th>
          </tr>
        </thead>
        <tbody class="ap-acc-earrings-rows"></tbody>
      </table>
      </div>
    </div>

    <div class="ap-acc-panel ap-acc-rings-panel">
      <p class="ap-acc-panel-title">Rings</p>
      <div class="ap-acc-table-scroll">
      <table class="ap-brace-compare-table ap-acc-combo-table">
        <thead>
          <tr>
            <th class="ap-brace-th-label">Line</th>
            <th class="ap-brace-th-low">Low</th>
            <th class="ap-brace-th-mid">Mid</th>
            <th class="ap-brace-th-high">High</th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-low">L</span><span class="ap-brace-label-low">L</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-low">M</span><span class="ap-brace-label-low">L</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-low">M</span><span class="ap-brace-label-low">M</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-mid">H</span><span class="ap-brace-label-mid">L</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-mid">H</span><span class="ap-brace-label-mid">M</span></th>
            <th class="ap-acc-th-combo"><span class="ap-brace-label-high">H</span><span class="ap-brace-label-high">H</span></th>
          </tr>
        </thead>
        <tbody class="ap-acc-rings-rows"></tbody>
      </table>
      </div>
    </div>

    <div class="ap-acc-panel ap-acc-universal-panel">
      <p class="ap-acc-panel-title">Flat Bonuses</p>
      <table class="ap-brace-compare-table">
        <thead>
          <tr>
            <th class="ap-brace-th-label">Line</th>
            <th class="ap-brace-th-low">Low</th>
            <th class="ap-brace-th-mid">Mid</th>
            <th class="ap-brace-th-high">High</th>
          </tr>
        </thead>
        <tbody class="ap-acc-universal-rows"></tbody>
      </table>
    </div>

    <!-- Accessory vs. Accessory: same relationship to the 4 panels above
         as Bracelet vs. Bracelet has to Bracelet Comparison - a full-piece
         swap (real typed Main Stat + all 3 real lines at once) instead of
         one line valued in isolation. ONE tool with a "Comparing" selector
         (Necklace/Ring/Earring) rather than 3 separate card pairs - the 3
         slot types share the same shape (Main Stat + 2 guaranteed lines +
         1 optional universal line), so relabeling one set of fields beats
         tripling the card count for something only compared one slot at a
         time. See computeAccessoryVsAccessory's own JS comment for the
         full methodology, including why the OTHER real ring/earring
         (not the one being replaced) gets its own isolated, mandatory
         "Other Ring"/"Other Earring" fields below rather than reading
         Gearing's ring2/earring2 fields directly or an opt-in checkbox
         defaulting to empty - this calculator doesn't surface which of
         your two real rings/earrings is "Ring 1" vs "Ring 2" anywhere,
         so there's no reliable way to tell Gearing's second slot apart
         from the one being replaced here, and "assumed empty" can never
         be true for a stat that always physically exists.
         Reuses .ap-esvs-card's plain label+select field-row shape (Main
         Stat/Line 1/Line 2 are tier-only, no free-typed line-type picker
         the way Bracelet vs. Bracelet's WP-kind lines need), not
         .ap-bvb-card's - only Line 3 (None/Flat AP/Flat WP) needs a
         type+tier pair, so only that one row borrows .ap-bvb-line-row.
         Line 1/2's tier includes a None option too (a real accessory's
         2 guaranteed lines can land on effects other than the 2 this
         calculator tracks) - resolves to 0, same as Line 3's None and
         every other None tier elsewhere on this page.
         Line 1/2's labels, the Main Stat range, and the Grid/Flat/AP%-
         WP%/Main Stat-Line3 result rows all relabel/toggle per the
         "Comparing" selector - see enforceAvbSlotUI in the JS.
         Main Stat/Line 3 (.ap-avb-wp-row, AVB_SLOT_LABELS' hasWpRow)
         shows for all three slots, and is placed LAST among the result
         rows so it reads as the closing row no matter which slot is
         selected - Necklace/Ring already end on it since their AP%/WP%
         Lines row stays hidden, and Earring's AP%/WP% Lines row
         (.ap-avb-lineratio-row, hasLineRatioRow) sits just above it for
         the same reason. hasLineRatioRow only shows for Earring - it's
         the sequential-decomposition counterpart to Main Stat/Line 3
         there (see computeAccessoryVsAccessory's own comment on
         mainStatLine3Ratio/lineRatio for why Earring needs this second
         row at all, unlike Ring/Necklace whose Line 1/2 already gets its
         own Grid/Flat row and would just show +0.00% here). -->
    <details class="ap-avb">
      <summary>
        <span class="ap-gear-summary-text"><span class="ap-gear-title">Accessory vs. Accessory</span><span class="ap-gear-summary-desc">Your equipped accessory against a candidate replacement, and both against neither</span></span>
      </summary>
      <div class="ap-brace-compare-body">
        <div class="ap-gear-card ap-gear-card--avb-options">
          <div class="ap-calc-field-row">
            <label class="ap-calc-field-label" for="ap-avb-slot">Comparing</label>
            <select id="ap-avb-slot" class="ap-avb-slot">
              <option value="necklace" selected>Necklace</option>
              <option value="earring">Earring</option>
              <option value="ring">Ring</option>
            </select>
          </div>
          <div class="ap-calc-field-row ap-avb-other-row">
            <label class="ap-calc-field-label">Other <span class="ap-avb-other-slot-label">Ring</span>'s Lines</label>
            <span class="ap-brace-info-icon" title="Rings and Earrings come in pairs. Enter your OTHER ring/earring's real values here.">i</span>
          </div>
          <div class="ap-avb-other-fields">
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label ap-avb-other-line1-label" for="ap-avb-other-line1-tier">Crit Rate</label>
              <select id="ap-avb-other-line1-tier" class="ap-avb-other-line1-tier">
                <option value="None">None</option>
                <option value="Low">0.40%</option>
                <option value="Mid" selected>0.95%</option>
                <option value="High">1.55%</option>
              </select>
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label ap-avb-other-line2-label" for="ap-avb-other-line2-tier">Crit Damage</label>
              <select id="ap-avb-other-line2-tier" class="ap-avb-other-line2-tier">
                <option value="None">None</option>
                <option value="Low">1.10%</option>
                <option value="Mid">2.40%</option>
                <option value="High" selected>4.00%</option>
              </select>
            </div>
          </div>
        </div>

        <div class="ap-esvs-cards">
          <div class="ap-esvs-card ap-esvs-card-a ap-avb-card-a">
            <p class="ap-gear-card-title ap-esvs-card-title">Accessory A<span class="ap-avb-equipped-badge"> (Currently Equipped)</span></p>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label" for="ap-avb-a-mainstat">Main Stat</label>
              <input type="number" id="ap-avb-a-mainstat" class="ap-avb-a-mainstat ap-gear-input-mid" min="15178" max="17857" step="1" value="15178">
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label ap-avb-a-line1-label" for="ap-avb-a-line1-tier">Additional Damage</label>
              <select id="ap-avb-a-line1-tier" class="ap-avb-a-line1-tier">
                <option value="None">None</option>
                <option value="Low">0.70%</option>
                <option value="Mid" selected>1.60%</option>
                <option value="High">2.60%</option>
              </select>
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label ap-avb-a-line2-label" for="ap-avb-a-line2-tier">Outgoing Damage</label>
              <select id="ap-avb-a-line2-tier" class="ap-avb-a-line2-tier">
                <option value="None">None</option>
                <option value="Low">0.55%</option>
                <option value="Mid" selected>1.20%</option>
                <option value="High">2.00%</option>
              </select>
            </div>
            <div class="ap-bvb-line-row">
              <select class="ap-avb-a-line3-type ap-bvb-line-type" aria-label="Accessory A Line 3 Type">
                <option value="none" selected>— Line 3: None —</option>
                <option value="ap_flat">Attack Power</option>
                <option value="wp_flat">Weapon Power</option>
              </select>
              <select class="ap-avb-a-line3-tier ap-bvb-line-tier" hidden disabled aria-label="Accessory A Line 3 Tier">
                <option value="Low">80 AP</option>
                <option value="Mid" selected>195 AP</option>
                <option value="High">390 AP</option>
              </select>
            </div>
            <div class="ap-esvs-results">
              <div class="ap-stat-card-row"><span class="ap-summary-label">vs No <span class="ap-avb-slot-label-vsnone">Necklace</span></span><span class="ap-bvb-vs-none ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-avb-grid-row"><span class="ap-summary-label ap-avb-grid-label">Additional Dmg</span><span class="ap-bvb-grid ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-avb-flat-row"><span class="ap-summary-label">Outgoing Dmg</span><span class="ap-bvb-flat ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-avb-lineratio-row"><span class="ap-summary-label">AP% / WP% Lines</span><span class="ap-bvb-lineratio ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-avb-wp-row"><span class="ap-summary-label">Main Stat / Line 3</span><span class="ap-bvb-wp ap-summary-value">—</span></div>
            </div>
          </div>
          <div class="ap-esvs-card ap-esvs-card-b ap-avb-card-b">
            <p class="ap-gear-card-title ap-esvs-card-title">Accessory B<span class="ap-avb-equipped-badge"> (Candidate)</span></p>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label" for="ap-avb-b-mainstat">Main Stat</label>
              <input type="number" id="ap-avb-b-mainstat" class="ap-avb-b-mainstat ap-gear-input-mid" min="15178" max="17857" step="1" value="17857">
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label ap-avb-b-line1-label" for="ap-avb-b-line1-tier">Additional Damage</label>
              <select id="ap-avb-b-line1-tier" class="ap-avb-b-line1-tier">
                <option value="None">None</option>
                <option value="Low">0.70%</option>
                <option value="Mid">1.60%</option>
                <option value="High" selected>2.60%</option>
              </select>
            </div>
            <div class="ap-calc-field-row">
              <label class="ap-calc-field-label ap-avb-b-line2-label" for="ap-avb-b-line2-tier">Outgoing Damage</label>
              <select id="ap-avb-b-line2-tier" class="ap-avb-b-line2-tier">
                <option value="None">None</option>
                <option value="Low">0.55%</option>
                <option value="Mid">1.20%</option>
                <option value="High" selected>2.00%</option>
              </select>
            </div>
            <div class="ap-bvb-line-row">
              <select class="ap-avb-b-line3-type ap-bvb-line-type" aria-label="Accessory B Line 3 Type">
                <option value="none" selected>— Line 3: None —</option>
                <option value="ap_flat">Attack Power</option>
                <option value="wp_flat">Weapon Power</option>
              </select>
              <select class="ap-avb-b-line3-tier ap-bvb-line-tier" hidden disabled aria-label="Accessory B Line 3 Tier">
                <option value="Low">80 AP</option>
                <option value="Mid" selected>195 AP</option>
                <option value="High">390 AP</option>
              </select>
            </div>
            <div class="ap-esvs-results">
              <div class="ap-stat-card-row"><span class="ap-summary-label">vs No <span class="ap-avb-slot-label-vsnone">Necklace</span></span><span class="ap-bvb-vs-none ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-avb-grid-row"><span class="ap-summary-label ap-avb-grid-label">Additional Dmg</span><span class="ap-bvb-grid ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-avb-flat-row"><span class="ap-summary-label">Outgoing Dmg</span><span class="ap-bvb-flat ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-avb-lineratio-row"><span class="ap-summary-label">AP% / WP% Lines</span><span class="ap-bvb-lineratio ap-summary-value">—</span></div>
              <div class="ap-stat-card-row ap-avb-wp-row"><span class="ap-summary-label">Main Stat / Line 3</span><span class="ap-bvb-wp ap-summary-value">—</span></div>
            </div>
          </div>
        </div>
        <div class="ap-esvs-summary">
          <p class="ap-bvb-diff-wrap"><span class="ap-esvs-diff ap-avb-diff">—</span></p>
        </div>

      </div>
    </details>
  </div>
</details>

<!-- ArkGrid (Chaos Core) Comparison: same idea and methodology as
     Bracelet Line Comparison above - see computeArkGridComparison's own
     JS comment for the full breakdown. Deliberately needs no inputs of
     its own: Chaos Core: Flashy/Stable/Attack already have "current
     gear" tracking elsewhere on this page (the Flashy Atk/Stable Atk
     fields above, and Chaos Core: Attack in the Gearing section), so
     their candidates are valued against THOSE fields zeroed out first,
     exactly like Bracelet zeroes its own tracked fields; the rest
     (Swift/Crushing/Smoldering/Absorbing/Weapon) have no existing field
     to double-count against, so they're valued as a straight addition
     on top of your current totals instead, same as Bracelet's own 5
     WP/AP rows. Chaos Core: Speed and each type's non-damage half (DR,
     Attack Speed, WP Cooldown, Healing) are excluded entirely - not DPS,
     same precedent as the Bracelet panel's own on-hit Atk/Move Speed
     line.

     One row per Core TYPE (8 rows, not 16) - Relic/Ancient are columns
     within a row via a two-level header (a Points group, then a Relic/
     Ancient sub-header colored the same red/orange as the Order Core
     table's relic/ancient figures) rather than doubling every row into a
     separate Relic line and Ancient line. The last column, under the 20
     Points group, is the DPS gain of upgrading that core from Relic to
     Ancient at 20 Points, worked out from the two 20 Points figures
     beside it (see computeArkGridComparison's own gradeCells comment). Reuses the Accessory panel's own
     .ap-acc-table-scroll/.ap-acc-combo-table pattern for the wider-
     than-narrow-viewport table, same reasoning as that panel's combo
     columns.

     Core deliberately does NOT use rowspan="2" (tried first, reverted) - a rowspan cell's border-bottom doesn't get a real
     border-collapse partner on its own far edge, so its bottom line had
     to be faked with box-shadow instead of a real border. That shadow
     and its neighbors' real collapsed borders are two different paint
     paths meeting at the same boundary pixel, which rendered as a
     visibly brighter seam where that column meets the Points groups.
     Real cells in BOTH rows for the Core column (one holding the text,
     the other a blank filler) give
     every header cell in this table the same real, collapsed
     border-bottom - one paint path table-wide, so there's nothing left to
     mismatch. Core's text sits in row 1 (blank filler below), on the same
     line as the 17/20 Points group headers. -->
<details class="ap-arkgrid-compare">
  <summary>
    <span class="ap-gear-summary-text"><span class="ap-gear-title">Ark Grid Core Comparison</span><span class="ap-gear-summary-desc">Each Core against an empty slot, and what upgrading each one from Relic to Ancient is worth</span></span>
  </summary>
  <div class="ap-brace-compare-body">
    <div class="ap-acc-table-scroll">
      <table class="ap-brace-compare-table ap-acc-combo-table ap-arkgrid-table">
        <thead>
          <tr>
            <th class="ap-brace-th-label">Chaos Core</th>
            <th class="ap-arkgrid-th-group" colspan="2">17 Points</th>
            <th class="ap-arkgrid-th-group" colspan="3">20 Points</th>
          </tr>
          <tr>
            <th class="ap-arkgrid-th-blank" aria-hidden="true"></th>
            <th class="ap-brace-th-low">Relic</th>
            <th class="ap-brace-th-high">Ancient</th>
            <th class="ap-brace-th-low">Relic</th>
            <th class="ap-brace-th-high">Ancient</th>
            <th title="DPS gain of upgrading this core from Relic to Ancient at 20 Points"><span class="grade-relic-val">R</span> &rarr; <span class="grade-ancient-val">A</span></th>
          </tr>
        </thead>
        <tbody class="ap-arkgrid-compare-rows"></tbody>
      </table>
    </div>
    <!-- Order Core table: the real DPS gain of upgrading each Order core from
         Relic to Ancient. Grade only changes a core's 17P line, so each row
         shows that line once with both grades' figures as relic/ancient (the
         line comes from core-options-data.js) and the gain. Needs no inputs:
         computeOrderCoreComparison reads order-core-data.js (which skill each
         line affects, and the Trixion shares of the build it is judged on)
         and renderOrderCoreComparison fills the body once at load. Hover a
         gain for how it was worked out. .ap-ordercore-table only re-sizes the
         columns of the shared Chaos Core table styling for one text column
         and one figure column. -->
    <div class="ap-acc-table-scroll">
      <table class="ap-brace-compare-table ap-acc-combo-table ap-arkgrid-table ap-ordercore-table">
        <thead>
          <tr>
            <th class="ap-brace-th-label">Order Core</th>
            <th class="ap-ordercore-th-line">17 Points (<span class="grade-relic-val">Relic</span>/<span class="grade-ancient-val">Ancient</span>)</th>
            <th>DPS Gain</th>
          </tr>
        </thead>
        <tbody class="ap-ordercore-compare-rows"></tbody>
      </table>
    </div>
  </div>
</details>

</div> <!-- end ap-gear-comp-group -->

</div> <!-- end ap-calc -->

## CPM Calculator

*Compares Trixion damage to raid damage across builds. Watch [this](https://www.youtube.com/watch?v=dlUS8vUaNLA) to learn about Trixion multipliers.*

<p class="page-banner page-banner-warning">This tool's data is imported from KR and is meant to provide an estimate, not a truly accurate result.</p>

<div class="cpm-calc">
<div class="cpm-rate-calc cpm-card">
<div class="cpm-card-head"><span class="cpm-card-title">Cast rate</span><span class="cpm-card-sub">Converts casts over time into CPM</span></div>
<div class="cpm-rate-calc-row">
<span class="cpm-rate-calc-label">Time elapsed<span class="ap-brace-info-icon cpm-rate-calc-info-icon" role="img" aria-label="Time elapsed: &quot;2m 3s&quot;, &quot;123s&quot; (bare number = seconds), or mm:ss / hh:mm:ss. Max 120m" title="Time elapsed: &quot;2m 3s&quot;, &quot;123s&quot; (bare number = seconds), or mm:ss / hh:mm:ss. Max 120m">i</span></span>
<span class="cpm-rate-calc-inputs">
<input type="text" class="cpm-rate-calc-time" placeholder="2m 3s" inputmode="text" autocomplete="off" maxlength="10" aria-label="Time elapsed, e.g. 2m 3s or 123 seconds, max 120m 60s">
<span class="cpm-rate-calc-x">&times;</span>
<input type="number" class="cpm-rate-calc-count" placeholder="31" min="0" max="999" step="1" aria-label="Number of casts, max 999">
</span>
<span class="cpm-rate-calc-result"><span class="cpm-rate-calc-result-value cpm-rate-calc-output-empty">—</span><span class="cpm-rate-calc-result-unit">CPM</span></span>
</div>
</div>
<div class="cpm-calc-row" data-build="333-ceiling">
<div class="cpm-calc-row-header">
<span class="cpm-calc-row-title">333 (Ceiling)</span>
<span class="cpm-calc-row-tag"></span>
<span class="cpm-calc-row-meta"></span>
<span class="cpm-calc-best-chip">Best</span>
</div>
<div class="cpm-calc-body">
<div class="cpm-calc-inputs">
<label class="cpm-calc-field">
<span class="cpm-calc-field-label">Raid CPM</span>
<input type="number" class="cpm-calc-raidcpm" step="0.1" min="0" max="20" placeholder="9.5">
</label>
<div class="cpm-calc-field">
<span class="cpm-calc-field-lead"><label class="cpm-calc-field-label" for="cpm-ba-333">Back Attack %</label><span class="ap-brace-info-icon cpm-calc-ba-info" role="img" aria-label="Enter the Back Attack Percentage shown in your in-game Combat Analyzer." title="Enter the Back Attack Percentage shown in your in-game Combat Analyzer.">i</span><span class="cpm-calc-ba-rate"></span></span>
<input id="cpm-ba-333" type="number" class="cpm-calc-ba-input" step="0.1" min="0" max="100" placeholder="80">
</div>
<label class="cpm-calc-field cpm-calc-field-muted">
<span class="cpm-calc-field-label">Trixion Multiplier</span>
<input type="number" class="cpm-calc-basemult-input" step="0.01" min="0.5" max="2">
</label>
</div>
<div class="cpm-calc-results">
<div class="cpm-calc-output">
<div class="cpm-calc-output-item">
<span class="cpm-calc-output-label">Adjusted Multiplier</span>
<span class="cpm-calc-adj-value">—</span>
</div>
<div class="cpm-calc-output-item cpm-calc-output-item-final">
<span class="cpm-calc-output-label">Final Multiplier</span>
<span class="cpm-calc-result-value">—</span>
</div>
</div>
<div class="stat-bar-track stat-bar-track-teal">
<div class="stat-bar-fill stat-bar-fill-teal cpm-calc-bar-fill" style="width: 0%"></div>
</div>
</div>
</div>
</div>

<div class="cpm-calc-row" data-build="111-classic">
<div class="cpm-calc-row-header">
<span class="cpm-calc-row-title">111 (Classic)</span>
<span class="cpm-calc-row-tag"></span>
<span class="cpm-calc-row-meta"></span>
<span class="cpm-calc-best-chip">Best</span>
</div>
<div class="cpm-calc-body">
<div class="cpm-calc-inputs">
<label class="cpm-calc-field">
<span class="cpm-calc-field-label">Raid CPM</span>
<input type="number" class="cpm-calc-raidcpm" step="0.1" min="0" max="20" placeholder="6.5">
</label>
<div class="cpm-calc-field">
<span class="cpm-calc-field-lead"><label class="cpm-calc-field-label" for="cpm-ba-111">Back Attack %</label><span class="ap-brace-info-icon cpm-calc-ba-info" role="img" aria-label="Enter the Back Attack Percentage shown in your in-game Combat Analyzer." title="Enter the Back Attack Percentage shown in your in-game Combat Analyzer.">i</span><span class="cpm-calc-ba-rate"></span></span>
<input id="cpm-ba-111" type="number" class="cpm-calc-ba-input" step="0.1" min="0" max="100" placeholder="92">
</div>
<label class="cpm-calc-field cpm-calc-field-muted">
<span class="cpm-calc-field-label">Trixion Multiplier</span>
<input type="number" class="cpm-calc-basemult-input" step="0.01" min="0.5" max="2">
</label>
</div>
<div class="cpm-calc-results">
<div class="cpm-calc-output">
<div class="cpm-calc-output-item">
<span class="cpm-calc-output-label">Adjusted Multiplier</span>
<span class="cpm-calc-adj-value">—</span>
</div>
<div class="cpm-calc-output-item cpm-calc-output-item-final">
<span class="cpm-calc-output-label">Final Multiplier</span>
<span class="cpm-calc-result-value">—</span>
</div>
</div>
<div class="stat-bar-track stat-bar-track-teal">
<div class="stat-bar-fill stat-bar-fill-teal cpm-calc-bar-fill" style="width: 0%"></div>
</div>
</div>
</div>
</div>

<div class="cpm-calc-row" data-build="222-speedy">
<div class="cpm-calc-row-header">
<span class="cpm-calc-row-title">222 (Speedy)</span>
<span class="cpm-calc-row-tag"></span>
<span class="cpm-calc-row-meta"></span>
<span class="cpm-calc-best-chip">Best</span>
</div>
<div class="cpm-calc-body">
<div class="cpm-calc-inputs">
<label class="cpm-calc-field">
<span class="cpm-calc-field-label">Raid CPM</span>
<input type="number" class="cpm-calc-raidcpm" step="0.1" min="0" max="20" placeholder="6">
</label>
<div class="cpm-calc-field">
<span class="cpm-calc-field-lead"><label class="cpm-calc-field-label" for="cpm-ba-222">Back Attack %</label><span class="ap-brace-info-icon cpm-calc-ba-info" role="img" aria-label="Enter the Back Attack Percentage shown in your in-game Combat Analyzer." title="Enter the Back Attack Percentage shown in your in-game Combat Analyzer.">i</span><span class="cpm-calc-ba-rate"></span></span>
<input id="cpm-ba-222" type="number" class="cpm-calc-ba-input" step="0.1" min="0" max="100" placeholder="84">
</div>
<label class="cpm-calc-field cpm-calc-field-muted">
<span class="cpm-calc-field-label">Trixion Multiplier</span>
<input type="number" class="cpm-calc-basemult-input" step="0.01" min="0.5" max="2">
</label>
</div>
<div class="cpm-calc-results">
<div class="cpm-calc-output">
<div class="cpm-calc-output-item">
<span class="cpm-calc-output-label">Adjusted Multiplier</span>
<span class="cpm-calc-adj-value">—</span>
</div>
<div class="cpm-calc-output-item cpm-calc-output-item-final">
<span class="cpm-calc-output-label">Final Multiplier</span>
<span class="cpm-calc-result-value">—</span>
</div>
</div>
<div class="stat-bar-track stat-bar-track-teal">
<div class="stat-bar-fill stat-bar-fill-teal cpm-calc-bar-fill" style="width: 0%"></div>
</div>
</div>
</div>
</div>

</div>

## Bid Calculator

*Finds the optimal auction bid amount based on personal intent.*

<div class="bid-calc">
<div class="bid-card bid-calc-controls">
<div class="bid-card-head"><span class="bid-card-title">Bid inputs</span></div>
<div class="bid-calc-field-row">
<label class="bid-calc-field-label" for="bid-market-price">Market Price</label>
<input type="text" inputmode="numeric" autocomplete="off" id="bid-market-price" class="bid-market-price" placeholder="e.g. 9,000">
</div>
<div class="bid-calc-field-row bid-calc-toggle" role="group" aria-label="Raid size">
<span class="bid-calc-field-label">Raid Size</span>
<span class="bid-calc-chips">
<button type="button" class="ap-build-chip bid-calc-chip" data-value="4" aria-pressed="false">4</button>
<button type="button" class="ap-build-chip bid-calc-chip ap-build-chip-active" data-value="8" aria-pressed="true">8</button>
<button type="button" class="ap-build-chip bid-calc-chip" data-value="16" aria-pressed="false">16</button>
<button type="button" class="ap-build-chip bid-calc-chip" data-value="custom" aria-pressed="false">Custom</button>
<input type="number" inputmode="numeric" id="bid-custom-raid-size" class="bid-custom-raid-size" min="2" step="1" placeholder="6" aria-label="Custom raid size" disabled>
</span>
</div>
<div class="bid-calc-field-row bid-calc-intent" role="group" aria-label="Bidding intent">
<span class="bid-calc-field-label">Intent</span>
<span class="bid-calc-chips">
<button type="button" class="ap-build-chip bid-calc-chip ap-build-chip-active" data-value="equal" aria-pressed="true" title="Splits the gold evenly - you and everyone else net the same amount.">Equal Profit</button>
<button type="button" class="ap-build-chip bid-calc-chip" data-value="punish" aria-pressed="false" title="Solid profit if you win - and outbidding you costs the rival more.">Profit &amp; Punish Next Bidder</button>
<button type="button" class="ap-build-chip bid-calc-chip" data-value="max" aria-pressed="false" title="Highest possible profit - if you get outbid, it just falls back to an even split.">Max Profit</button>
</span>
</div>
</div>
<div class="bid-card bid-calc-output">
<div class="bid-card-head"><span class="bid-card-title">Result</span></div>
<div class="bid-calc-result">
<span class="bid-calc-result-text">
<span class="bid-calc-result-label">Amount to Bid</span>
<span class="bid-calc-result-value">—</span>
</span>
<button type="button" class="bid-calc-copy-btn" aria-label="Copy amount to bid" disabled>
<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="13" height="13" rx="2"></rect><path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"></path></svg>
<span class="bid-calc-copy-label">Copy</span>
</button>
</div>
<table class="bid-calc-table">
<thead>
<tr>
<th><span class="dbc-sr-only">Bidder</span></th>
<th>Bid</th>
<th>Profit</th>
<th>Party Profit</th>
</tr>
</thead>
<tbody>
<tr class="bid-calc-row-you">
<td class="bid-calc-row-label">You</td>
<td class="bid-calc-you-bid">—</td>
<td class="bid-calc-you-profit">—</td>
<td class="bid-calc-you-party">—</td>
</tr>
<tr class="bid-calc-row-next">
<td class="bid-calc-row-label">Next Bidder</td>
<td class="bid-calc-next-bid">—</td>
<td class="bid-calc-next-profit">—</td>
<td class="bid-calc-next-party">—</td>
</tr>
</tbody>
</table>
<p class="bid-calc-footnote">Party Profit is each other member's cut if that row wins. Next Bidder needs a +10% raise to outbid you.</p>
</div>
</div>

## Bonus Skill Codes

=== "Early Paradise"

    ```
    6DA43AC633E2CEC99E42A67CC7C650EF321176822375B4CE0FFFFD98E40F5C56F2FBEE9A1A60DBB0DE1D6F4FA2F83C63D4350F09E0A43F4536D632FEFD5E1B05
    ```

    - For the early Crucible levels, when Paradise equipment is at low restoration levels.

=== "Late Paradise"

    ```
    BFE03CBB4F77DF0F01E5140695FA2010C9B1D47B03BBE27D7855E04EE259B1CA012D2AFD8D558CB98EE607B5D6FDB071244ABF56DDE760D513AC66FC26C6FBC8
    ```

    - For the later Crucible levels, when Paradise equipment is at higher restoration levels.

=== "Chaos Dungeon"

    ```
    5BC069F349F703CA2B9B9B732BB3629E493826BE8BEA2FF11FF1575D1258D07FAA57A9FADBF188946EF1E2DB1CD6779759FF6F7EA4138A86EB19F6505242CC98
    ```
    
    - Basic skill loadout without any requirements that can be used for Chaos Dungeons.

=== "111 (Void Skip)"

    ```
    FB388C4F19F70DE5311D21E59D93BE5D1B9935691AB3B6F2457D466875600C7A581AE3DFA172017D17440BEC09FB7A05BEE420C68F6788139A428497A91B802E
    ```

    - Alternative to Standard RE. KR guide is available in Useful Links section.

## Useful Links

<!-- Four link groups. Each .link-group is one card: a title, then one item
     per link (name as the link, a short description under it). The accent
     (pink, teal, lavender, gold) only tints the card; pick any. Descriptions
     may hold a glossary span like any other inline text. -->

<div class="link-groups" markdown>

<div class="link-group" data-accent="pink" markdown>

<p class="link-group-title">Calculators</p>

- [Arsonistic's Calculator](https://docs.google.com/spreadsheets/d/1_0J7liyM_yw16pyn6TKlF1YGaIt5n_A9hSoLnT3yTUc/edit?usp=sharing) <span class="link-desc">Tune KS/LB, bracelet, answers ALL gearing questions</span>
- [Astrogem Calculator](https://www.loseii.com/loa-astrogem-calc/) <span class="link-desc">Modern Astrogem calculator and advisor</span>
- [Astrogem Optimizer](https://airplaner.github.io/lostark-arkgrid-gem-locator-v2/) <span class="link-desc">Screen-capture min-maxing for Ark Grid</span>

</div>

<div class="link-group" data-accent="teal" markdown>

<p class="link-group-title">Logs and Tools</p>

- [Lost Ark Bible](https://lostark.bible/) <span class="link-desc">Logs and raid statistics</span>
- [LOA Logs](https://github.com/snoww/loa-logs) <span class="link-desc"><span class="skill-mention" data-glossary-id="dpsmeter">DPS meter</span> download</span>

</div>

<div class="link-group" data-accent="purple" markdown>

<p class="link-group-title">Guides</p>

- [Lost Ark Nexus](https://lostark-nexus-archive.pages.dev/guides/deathblade/) <span class="link-desc">For pre-Ark Grid Standard RE build</span>
- [Fatal Wave Dump](https://docs.google.com/document/d/1vs1YC_7adaYwtfN9cHO3x2KuMPq6GcKRlGo5vnsN4Lk/edit) <span class="link-desc">For 333 Standard (spincutter) NA build</span>
- [Maxroll](https://maxroll.gg/lost-ark) <span class="link-desc">Resources for beginners</span>

</div>

<div class="link-group" data-accent="gold" markdown>

<p class="link-group-title">Korean Guides (Inven)</p>

- [Inven RE Guide](https://www.inven.co.kr/board/lostark/5497/140080) <span class="link-desc">Korean guide for 333, 111 HH and Void Skip</span>
- [Inven 313 Guide](https://www.inven.co.kr/board/lostark/5497/171285) <span class="link-desc">Korean guide for 313 RE</span>
- [Inven 222 Guide](https://www.inven.co.kr/board/lostark/5497/175796) <span class="link-desc">Korean guide for 222 Surge</span>

</div>

</div>
