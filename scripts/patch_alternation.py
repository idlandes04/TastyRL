"""Apply these edits after the project dataset and credit hooks."""
def install(base):
    def edit(file, pairs):
        path=base/"open_instruct"/file
        s=path.read_text()
        for old,new in pairs:
            assert s.count(old)==1,(file,old)
            s=s.replace(old,new)
        path.write_text(s)
    edit("data_loader.py",[
        ("        self.generation_ready.wait()\n\n        for step", "        for step"),
        ("            enqueue_step(self, step,", "            self.generation_ready.wait()\n            self.generation_ready.clear()\n            enqueue_step(self, step,"),
        ("    def allow_generation(self):","    def wait_prepared(self, step):\n        from alternate_gpu import wait_prepared\n        wait_prepared(self, step)\n\n    def allow_generation(self):")])
    edit("vllm_utils.py",[
        ("        engine_args.disable_log_stats = True","        engine_args.enable_sleep_mode = True\n        engine_args.disable_log_stats = True"),
        ("    def reset_prefix_cache(self) -> None:", "    def set_awake(self, awake):\n        operation = self.llm_engine.wake_up() if awake else self.llm_engine.sleep(level=1)\n        self._run_async(operation)\n\n    def reset_prefix_cache(self) -> None:")])
    edit("grpo_fast.py",[
        ('                torch.save(model_to_save.state_dict(), os.path.join(ref_policy_dir, "pytorch_model.bin"))',
         '                from state_audit import save_reference\n                save_reference(model_to_save, os.path.join(ref_policy_dir, "pytorch_model.bin"))'),
        ("        self.optimizer = torch.optim.AdamW(optim_params, lr=args.learning_rate, fused=args.fused_optimizer)",
         "        from bitsandbytes.optim import AdamW8bit\n        ds_config['zero_allow_untested_optimizer'] = True\n        self.optimizer = AdamW8bit(optim_params, lr=args.learning_rate, betas=(0.9, 0.999), eps=1e-8, weight_decay=0.01)"),
        ('        ds_config["train_micro_batch_size_per_gpu"] =', '        ds_config["bf16"].update(bf16_master_weights_and_grads=True, bf16_optimizer_states=True)\n        ds_config["train_micro_batch_size_per_gpu"] ='),
        ('        client_state["rng_states"] = rng_states', '        from state_audit import fingerprint\n        client_state["full_state_fingerprint"] = fingerprint(self)\n        client_state["rng_states"] = rng_states'),
        ('                optimization_steps_done = states["training_step"]', '                optimization_steps_done = states["training_step"]\n                from state_audit import verify\n                verify(self, states["full_state_fingerprint"], args.checkpoint_state_dir, optimization_steps_done)'),
        ("    def broadcast_to_vllm(self):","    def park_optimizer(self):\n        from alternate_gpu import park_optimizer\n        park_optimizer(self)\n\n    def restore_optimizer(self):\n        self.model.reload_states()\n\n    def broadcast_to_vllm(self):"),
        ('    logger.info("======== ✅ weight sync thread starts =========")','    from alternate_gpu import before_update, next_generation\n    prep = ray.get_actor("data_prep_singleton")'),
        ("""    weight_sync_trigger_event = threading.Event()
    weight_sync_thread_future = executor.submit(
        weight_sync_thread,
        args,
        stop_event,
        weight_sync_trigger_event,
        policy_group,
        actor_manager,
        weight_sync_metrics_Q,
        resume_training_step,
    )
""", ""),
        ("        [f.result() for f in [weight_sync_thread_future] if f.done()]\n",""),
        ("        num_step_tokens = one_training_step(","        before_update(training_step, vllm_engines, policy_group.models, prep)\n        num_step_tokens = one_training_step("),
        ("        weight_sync_trigger_event.set()\n\n        maybe_evaluate(", "        if training_step < args.num_training_steps:\n            next_generation(vllm_engines, policy_group.models, prep)\n\n        maybe_evaluate("),
        ("        ray.get([m.broadcast_to_vllm.remote() for m in policy_group.models])\n        ray.get(_data_prep_actor.allow_generation.remote())","        for refs in ray.get([m.broadcast_to_vllm.remote() for m in policy_group.models]):\n            ray.get(refs)\n        ray.get(_data_prep_actor.allow_generation.remote())")])
