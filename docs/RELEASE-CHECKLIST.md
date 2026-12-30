# v1.0 release checklist

Candidate only; no stable release has been published.

- [ ] Python checks pass on both supported CI versions.
- [ ] Remotion registry generation and TypeScript checks pass.
- [ ] FFmpeg synthetic recording and proxy smoke test pass.
- [ ] Dependency audits pass or findings are documented and addressed.
- [ ] Review actual vertical templates in Remotion Studio and capture a representative demo.
- [ ] Test the full pipeline on a real recording with authorized service credentials.
- [ ] Review upstream attribution and bundled media licenses.
- [ ] Publish a version tag and release notes after validation.

The Media and dependency checks workflow produces a downloadable synthetic-media-demo artifact on success. It demonstrates recording/proxy processing, not the complete editor.

For lower CPU load, proxy generation defaults to one worker and two encoder threads. Set APPEDITVIDEO_WORKERS and APPEDITVIDEO_THREADS to positive integers to tune throughput. Actual CPU use depends on FFmpeg and hardware.
