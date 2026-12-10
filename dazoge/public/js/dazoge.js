/* dazoge.org public site scripts: nav marker hover is pure CSS; this file only drives the application form. */
(function () {
	// Georgian capitals (Mtavruli) for headings: modern browsers do this through CSS text-transform,
	// this makes it work everywhere. Idempotent.
	function caps() {
		var els = document.querySelectorAll(".dz-site *");
		for (var i = 0; i < els.length; i++) {
			var el = els[i];
			if (getComputedStyle(el).textTransform !== "uppercase") continue;
			var walker = document.createTreeWalker(el, NodeFilter.SHOW_TEXT), n;
			while ((n = walker.nextNode())) n.nodeValue = n.nodeValue.toUpperCase();
			el.style.textTransform = "none";
		}
	}
	if (document.readyState !== "loading") caps(); else document.addEventListener("DOMContentLoaded", caps);

	var form = document.getElementById("dz-apply");
	if (!form) return;

	var models = JSON.parse(document.getElementById("dz-models").textContent || "[]");
	var man = document.getElementById("dz-man");
	var mod = document.getElementById("dz-model");
	var msg = document.getElementById("dz-msg");

	function fillModels(selected) {
		var m = man.value;
		mod.innerHTML = "";
		var first = document.createElement("option");
		first.value = "";
		first.textContent = m ? "— აირჩიეთ —" : "— ჯერ აირჩიეთ მწარმოებელი —";
		mod.appendChild(first);
		models.filter(function (x) { return x.manufacturer === m; }).forEach(function (x) {
			var o = document.createElement("option");
			o.value = x.slug; o.textContent = x.title;
			if (x.slug === selected) o.selected = true;
			mod.appendChild(o);
		});
	}
	man.addEventListener("change", function () { fillModels(""); });

	// opened from a model page: /apply?model=<slug>
	var pre = form.getAttribute("data-model");
	if (pre) {
		var hit = models.filter(function (x) { return x.slug === pre; })[0];
		if (hit) { man.value = hit.manufacturer; fillModels(hit.slug); }
	}

	function say(text, ok) { msg.textContent = text; msg.className = "dz-form-msg " + (ok ? "is-ok" : "is-err"); }

	form.addEventListener("submit", function (e) {
		e.preventDefault();
		if (!form.reportValidity()) return;
		var btn = form.querySelector("button[type=submit]");
		btn.disabled = true; say("იგზავნება…", true);
		var data = new FormData(form);
		var token = (window.frappe && frappe.csrf_token) || window.csrf_token || "";
		fetch("/api/method/dazoge.api.submit_application", {
			method: "POST", body: data, headers: { "X-Frappe-CSRF-Token": token, "Accept": "application/json" }, credentials: "same-origin"
		}).then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
		.then(function (res) {
			if (res.ok && res.j.message && res.j.message.ok) {
				form.reset(); fillModels(""); btn.disabled = false;
				say("მადლობა! განაცხადი მიღებულია, მწარმოებელი დაგიკავშირდებათ.", true);
			} else {
				var m = "გაგზავნა ვერ მოხერხდა.";
				try { var s = JSON.parse(res.j._server_messages)[0]; m = JSON.parse(s).message.replace(/<[^>]+>/g, ""); } catch (_) {}
				say(m, false); btn.disabled = false;
			}
		}).catch(function () { say("კავშირის შეცდომა. სცადეთ თავიდან.", false); btn.disabled = false; });
	});
})();
