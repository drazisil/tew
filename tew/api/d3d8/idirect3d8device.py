"""IDirect3DDevice8 COM vtable — 97 slots.

Vtable slot order (matches d3d8.h):
  [0]   QueryInterface(REFIID, void**)
  [1]   AddRef()
  [2]   Release()
  [3]   TestCooperativeLevel()
  [4]   GetAvailableTextureMem() -> UINT
  [5]   ResourceManagerDiscardBytes(Bytes)
  [6]   GetDirect3D(IDirect3D8**)
  [7]   GetDeviceCaps(D3DCAPS8*)
  [8]   GetDisplayMode(D3DDISPLAYMODE*)
  [9]   GetCreationParameters(D3DDEVICE_CREATION_PARAMETERS*)
  [10]  SetCursorProperties(XHotSpot, YHotSpot, IDirect3DSurface8*)
  [11]  SetCursorPosition(X, Y, Flags)
  [12]  ShowCursor(bShow) -> BOOL
  [13]  CreateAdditionalSwapChain(D3DPRESENT_PARAMETERS*, IDirect3DSwapChain8**)
  [14]  Reset(D3DPRESENT_PARAMETERS*)
  [15]  Present(pSrc, pDest, hWnd, pRegion)
  [16]  GetBackBuffer(UINT, D3DBACKBUFFER_TYPE, IDirect3DSurface8**)
  [17]  GetRasterStatus(D3DRASTER_STATUS*)
  [18]  SetGammaRamp(Flags, D3DGAMMARAMP*)
  [19]  GetGammaRamp(D3DGAMMARAMP*)
  [20]  CreateTexture(W, H, Levels, Usage, Fmt, Pool, IDirect3DTexture8**)
  [21]  CreateVolumeTexture(W, H, D, Levels, Usage, Fmt, Pool, IDirect3DVolumeTexture8**)
  [22]  CreateCubeTexture(EdgeLength, Levels, Usage, Fmt, Pool, IDirect3DCubeTexture8**)
  [23]  CreateVertexBuffer(Length, Usage, FVF, Pool, IDirect3DVertexBuffer8**)
  [24]  CreateIndexBuffer(Length, Usage, Fmt, Pool, IDirect3DIndexBuffer8**)
  [25]  CreateRenderTarget(W, H, Fmt, MultiSample, Lockable, IDirect3DSurface8**)
  [26]  CreateDepthStencilSurface(W, H, Fmt, MultiSample, IDirect3DSurface8**)
  [27]  CreateImageSurface(W, H, Fmt, IDirect3DSurface8**)
  [28]  CopyRects(...)
  [29]  UpdateTexture(pSrc, pDest)
  [30]  GetFrontBuffer(IDirect3DSurface8*)
  [31]  SetRenderTarget(pRT, pNewZStencil)
  [32]  GetRenderTarget(IDirect3DSurface8**)
  [33]  GetDepthStencilSurface(IDirect3DSurface8**)
  [34]  BeginScene()
  [35]  EndScene()
  [36]  Clear(Count, pRects, Flags, Color, Z, Stencil)
  [37]  SetTransform(State, pMatrix)
  [38]  GetTransform(State, pMatrix)
  [39]  MultiplyTransform(State, pMatrix)
  [40]  SetViewport(D3DVIEWPORT8*)
  [41]  GetViewport(D3DVIEWPORT8*)
  [42]  SetMaterial(D3DMATERIAL8*)
  [43]  GetMaterial(D3DMATERIAL8*)
  [44]  SetLight(Index, D3DLIGHT8*)
  [45]  GetLight(Index, D3DLIGHT8*)
  [46]  LightEnable(Index, Enable)
  [47]  GetLightEnable(Index, pEnable)
  [48]  SetClipPlane(Index, pPlane)
  [49]  GetClipPlane(Index, pPlane)
  [50]  SetRenderState(State, Value)
  [51]  GetRenderState(State, DWORD* pValue)
  [52]  BeginStateBlock()
  [53]  EndStateBlock(DWORD* pToken)
  [54]  ApplyStateBlock(Token)
  [55]  CaptureStateBlock(Token)
  [56]  DeleteStateBlock(Token)
  [57]  CreateStateBlock(Type, DWORD* pToken)
  [58]  SetClipStatus(D3DCLIPSTATUS8*)
  [59]  GetClipStatus(D3DCLIPSTATUS8*)
  [60]  GetTexture(Stage, IDirect3DBaseTexture8**)
  [61]  SetTexture(Stage, IDirect3DBaseTexture8*)
  [62]  GetTextureStageState(Stage, Type, DWORD* pValue)
  [63]  SetTextureStageState(Stage, Type, Value)
  [64]  ValidateDevice(DWORD* pNumPasses)
  [65]  GetInfo(DevInfoID, pDevInfoStruct, DevInfoStructSize)
  [66]  SetPaletteEntries(PaletteNumber, pEntries)
  [67]  GetPaletteEntries(PaletteNumber, pEntries)
  [68]  SetCurrentTexturePalette(PaletteNumber)
  [69]  GetCurrentTexturePalette(pPaletteNumber)
  [70]  DrawPrimitive(PrimType, StartVertex, PrimCount)
  [71]  DrawIndexedPrimitive(PrimType, minIndex, NumVerts, startIndex, primCount)
  [72]  DrawPrimitiveUP(PrimType, PrimCount, pVertexStreamZeroData, VertexStreamZeroStride)
  [73]  DrawIndexedPrimitiveUP(8 args)
  [74]  ProcessVertices(SrcStartIndex, DestIndex, VertexCount, pDestBuffer, Flags)
  [75]  CreateVertexShader(pDecl, pFunction, DWORD* pHandle, Usage)
  [76]  SetVertexShader(Handle)
  [77]  GetVertexShader(DWORD* pHandle)
  [78]  DeleteVertexShader(Handle)
  [79]  SetVertexShaderConstant(Register, pConstantData, ConstantCount)
  [80]  GetVertexShaderConstant(Register, pConstantData, ConstantCount)
  [81]  GetVertexShaderDeclaration(Handle, pData, pSizeOfData)
  [82]  GetVertexShaderFunction(Handle, pData, pSizeOfData)
  [83]  SetStreamSource(StreamNumber, pStreamData, Stride)
  [84]  GetStreamSource(StreamNumber, IDirect3DVertexBuffer8**, UINT* pStride)
  [85]  SetIndices(pIndexData, BaseVertexIndex)
  [86]  GetIndices(IDirect3DIndexBuffer8**, UINT* pBaseVertexIndex)
  [87]  CreatePixelShader(pFunction, DWORD* pHandle)
  [88]  SetPixelShader(Handle)
  [89]  GetPixelShader(DWORD* pHandle)
  [90]  DeletePixelShader(Handle)
  [91]  SetPixelShaderConstant(Register, pConstantData, ConstantCount)
  [92]  GetPixelShaderConstant(Register, pConstantData, ConstantCount)
  [93]  GetPixelShaderFunction(Handle, pData, pSizeOfData)
  [94]  DrawRectPatch(Handle, pNumSegs, pTriPatchInfo)
  [95]  DrawTriPatch(Handle, pNumSegs, pTriPatchInfo)
  [96]  DeletePatch(Handle)
"""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tew.api.win32_handlers import Win32Handlers
    from tew.api.window_manager import WindowManager
    from tew.hardware.cpu_zig import ZigCPU as CPU
    from tew.hardware.memory import Memory

import ctypes
import os
import struct as _struct

from tew.api.d3d8 import _state
from tew.api.d3d8._caps import _fill_d3d_caps8
from tew.api.d3d8._helpers import (
    _alloc_registry,
    _alloc_resource_obj,
    _alloc_surface_obj,
    surface_origin,
    _alloc_texture_obj,
    _com_stub,
    _set_eax,
    vk_pump,
)
from tew.api.d3d8._layout import D3D8_OBJ, D3DDEV_OBJ, S_OK
from tew.api.d3d8.idirect3d8resource import _dec_ref_and_maybe_free, _ref_counts
from tew.api.d3d8.idirect3d8texture import _get_surface_ptr
from tew.api.win32_handlers import log_register_dump
from tew.hardware.cpu_zig import EAX, ESP
from tew.logger import logger

# D3DRS_* values the pipeline depends on, and their D3D8 defaults.
_RS_ZENABLE, _RS_SRCBLEND, _RS_DESTBLEND, _RS_ALPHABLENDENABLE = 7, 19, 20, 27
_RS_DEFAULTS = {_RS_ZENABLE: 1, _RS_SRCBLEND: 2, _RS_DESTBLEND: 1, _RS_ALPHABLENDENABLE: 0}


def _current_pipeline():
    """The graphics pipeline for the blend state the game last set, created on
    first use and cached. Falls back to D3D8's defaults (blend off, ONE/ZERO)
    for states the game hasn't set yet."""
    rs = _state._render_states
    key = (bool(rs.get(_RS_ALPHABLENDENABLE, _RS_DEFAULTS[_RS_ALPHABLENDENABLE])),
           rs.get(_RS_SRCBLEND, _RS_DEFAULTS[_RS_SRCBLEND]),
           rs.get(_RS_DESTBLEND, _RS_DEFAULTS[_RS_DESTBLEND]))
    pipe = _state._vk_pipeline_cache.get(key)
    if pipe is None:
        from tew.api.d3d8._pipeline import create_pipeline
        pipe, _ = create_pipeline(_state._vk_device, _state._vk_render_pass,
                                  _state._vk_descriptor_set_layout,
                                  blend_enable=key[0], src_blend=key[1], dst_blend=key[2],
                                  layout=_state._vk_pipeline_layout)
        _state._vk_pipeline_cache[key] = pipe
        logger.info("d3d8", f"Created pipeline for blend enable={key[0]} src={key[1]} dst={key[2]}")
    return pipe


def _viewport_rect_px() -> tuple[int, int, int, int]:
    """The current D3D viewport as (x, y, w, h) in swapchain pixels. D3D clips
    both Clear and drawing to it; with no SetViewport yet it is the whole
    backbuffer. Game coordinates are logical, so scale to the physical
    swapchain (WINDOW_SCALE)."""
    sw, sh = _state._vk_swapchain_width, _state._vk_swapchain_height
    vp = _state._viewport
    if vp is None:
        return 0, 0, sw, sh
    sx = sw / float(_state._vk_logical_width or sw)
    sy = sh / float(_state._vk_logical_height or sh)
    x0 = max(0, int(vp[0] * sx))
    y0 = max(0, int(vp[1] * sy))
    x1 = min(sw, int(round((vp[0] + vp[2]) * sx)))
    y1 = min(sh, int(round((vp[1] + vp[3]) * sy)))
    return x0, y0, max(0, x1 - x0), max(0, y1 - y0)


def _d3dcolor_to_rgba(dif: int) -> tuple[float, float, float, float]:
    """Decode a D3DCOLOR DWORD (0xAARRGGBB) into (r, g, b, a) floats in
    [0, 1], in the order a plain vec4 vertex attribute needs.

    FIXED: previously the caller packed these as (b, g, r, a) to mirror
    D3DCOLOR's byte layout, but the vertex attribute is a plain vec4 -- the
    GPU just fills .xyzw in memory order, and the fragment shader
    multiplies it straight into the output with no "this is BGRA"
    reinterpretation. That silently swapped red and blue for any non-gray
    vertex color (white/gray is swap-invariant, which is why it went
    unnoticed). Returning (r, g, b, a) here means plain vec4 .xyzw order
    already means the right thing.
    """
    r = ((dif >> 16) & 0xFF) / 255.0
    g = ((dif >>  8) & 0xFF) / 255.0
    b = ((dif >>  0) & 0xFF) / 255.0
    a = ((dif >> 24) & 0xFF) / 255.0
    return r, g, b, a


D3DPT_LINELIST     = 2 # Not yet supported; needs research
D3DPT_TRIANGLELIST = 4
D3DPT_TRIANGLEFAN = 6


def _get_vertex_indices(prim_type: int, prim_count: int) -> list[int] | None:
    """Source-vertex index (relative to StartVertex) for each corner of the
    triangle list DrawPrimitive uploads, or None for a primitive type tew does
    not draw. A list of n lines reads 2*n vertices, a list of n triangles 
    reads 3*n vertices, and a fan of n triangles reads n+2 vertices. 
    The returned list is the order the pipeline will read them in, 
    so for a triangle fan it is [0, 1, 2, 0, 2, 3, 0, 3, 4] for prim_count=3.
    """
    if prim_type == D3DPT_LINELIST:
        return list(range(prim_count * 2))
    if prim_type == D3DPT_TRIANGLELIST:
        return list(range(prim_count * 3))
    if prim_type == D3DPT_TRIANGLEFAN:
        return [v for t in range(prim_count) for v in (0, t + 1, t + 2)]
    return None


def make_vtable(stubs: Win32Handlers, memory: Memory, window_manager: WindowManager) -> list[int]:
    """Return the 97 trampoline addresses for the IDirect3DDevice8 vtable."""

    def _ok(name: str, arg_bytes: int) -> int:
        return _com_stub(stubs, "d3d8dev", name,
            lambda cpu, mem: _set_eax(cpu, S_OK), arg_bytes, memory, D3DDEV_OBJ)

    def _void(name: str, arg_bytes: int) -> int:
        return _com_stub(stubs, "d3d8dev", name,
            lambda cpu, mem: None, arg_bytes, memory, D3DDEV_OBJ)

    def _uint(name: str, arg_bytes: int, val: int) -> int:
        return _com_stub(stubs, "d3d8dev", name,
            lambda cpu, mem: _set_eax(cpu, val), arg_bytes, memory, D3DDEV_OBJ)

    def _halt(name: str, arg_bytes: int) -> int:
        def _handler(cpu: CPU, mem: Memory) -> None:
            logger.error("d3d8", f"UNIMPLEMENTED: {name} — halting")
            log_register_dump(cpu, "d3d8")
            cpu.halted = True
            cpu.fatal_halt = True
        return _com_stub(stubs, "d3d8dev", name, _handler, arg_bytes, memory, D3DDEV_OBJ)

    # [6] GetDirect3D(IDirect3D8**)
    def _get_direct3d(cpu: CPU, mem: Memory) -> None:
        pp = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        if pp:
            mem.write32(pp, D3D8_OBJ)
        cpu.regs[EAX] = S_OK

    # [7] GetDeviceCaps(D3DCAPS8*)
    def _get_device_caps(cpu: CPU, mem: Memory) -> None:
        p_caps = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        _fill_d3d_caps8(p_caps, mem)
        cpu.regs[EAX] = S_OK

    # [8] GetDisplayMode(D3DDISPLAYMODE*)
    def _get_display_mode(cpu: CPU, mem: Memory) -> None:
        p_mode = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        if p_mode:
            mem.write32(p_mode,      800)
            mem.write32(p_mode + 4,  600)
            mem.write32(p_mode + 8,  60)
            mem.write32(p_mode + 12, 0x16)
        cpu.regs[EAX] = S_OK

    # [9] GetCreationParameters(D3DDEVICE_CREATION_PARAMETERS*)
    def _get_creation_params(cpu: CPU, mem: Memory) -> None:
        p = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        if p:
            mem.write32(p,      0)       # AdapterOrdinal
            mem.write32(p + 4,  1)       # DeviceType = D3DDEVTYPE_HAL
            mem.write32(p + 8,  0xABCD)  # hFocusWindow (fake HWND)
            mem.write32(p + 12, 0x40)    # BehaviorFlags = D3DCREATE_HARDWARE_VERTEXPROCESSING
        cpu.regs[EAX] = S_OK

    # [10] SetCursorProperties(XHotSpot, YHotSpot, IDirect3DSurface8*)
    #
    # FIXED (2026-09-05): was a lying no-op (`_ok`) that returned S_OK without
    # ever telling anything to display a cursor image. Real D3D8 requires the
    # surface to be D3DFMT_A8R8G8B8 (32-bit ARGB) -- same byte layout Clear()
    # already assumes for D3DCOLOR (byte 0=B, 1=G, 2=R, 3=A, i.e. a little-
    # endian 0xAARRGGBB u32) -- so no format-conversion is needed, just a
    # direct read of the surface's pixel bytes into an SDL cursor.
    def _set_cursor_properties(cpu: CPU, mem: Memory) -> None:
        x_hot = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        y_hot = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        surf  = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        if not surf:
            logger.warn("d3d8", "SetCursorProperties: NULL surface")
            cpu.regs[EAX] = S_OK
            return

        data_ptr = mem.read32((surf + 4)  & 0xFFFFFFFF)
        width    = mem.read32((surf + 12) & 0xFFFFFFFF)
        height   = mem.read32((surf + 16) & 0xFFFFFFFF)
        if width == 0 or height == 0 or data_ptr == 0:
            logger.warn("d3d8",
                f"SetCursorProperties: degenerate surface {width}x{height} data_ptr=0x{data_ptr:x}")
            cpu.regs[EAX] = S_OK
            return

        try:
            from sdl2 import (
                SDL_CreateColorCursor,
                SDL_CreateRGBSurfaceFrom,
                SDL_FreeCursor,
                SDL_FreeSurface,
                SDL_SetCursor,
            )
            pitch = width * 4
            # FIXED (2026-09-14): was width*height*4 individual read8()
            # ctypes calls (over a million for a 512x512 texture) -- same
            # disease as the HeapAlloc zero-fill fix, confirmed by profiling.
            # read_bytes() reads the shared backing buffer directly in one call.
            raw = mem.read_bytes(data_ptr & 0xFFFFFFFF, width * height * 4)
            pixel_buf = (ctypes.c_uint8 * len(raw)).from_buffer_copy(raw)
            sdl_surface = SDL_CreateRGBSurfaceFrom(
                ctypes.cast(pixel_buf, ctypes.c_void_p),
                width, height, 32, pitch,
                0x00FF0000,  # Rmask
                0x0000FF00,  # Gmask
                0x000000FF,  # Bmask
                0xFF000000,  # Amask
            )
            if not sdl_surface:
                logger.warn("d3d8", "SetCursorProperties: SDL_CreateRGBSurfaceFrom failed")
                cpu.regs[EAX] = S_OK
                return
            cursor = SDL_CreateColorCursor(sdl_surface, x_hot, y_hot)
            SDL_FreeSurface(sdl_surface)
            if not cursor:
                logger.warn("d3d8", "SetCursorProperties: SDL_CreateColorCursor failed")
                cpu.regs[EAX] = S_OK
                return
            if _state._cursor_sdl_handle is not None:
                SDL_FreeCursor(_state._cursor_sdl_handle)
            _state._cursor_sdl_handle = cursor
            SDL_SetCursor(cursor)
            logger.info("d3d8",
                f"SetCursorProperties: OK {width}x{height} hotspot=({x_hot},{y_hot})")
        except Exception as exc:
            logger.warn("d3d8", f"SetCursorProperties failed: {type(exc).__name__}: {exc}")
        cpu.regs[EAX] = S_OK

    # [12] ShowCursor(BOOL bShow) -> BOOL (previous visibility)
    #
    # FIXED (2026-09-05): was a lying no-op (`_uint`) that always returned 0
    # without ever calling SDL_ShowCursor -- so even a correctly-set custom
    # cursor image (once SetCursorProperties above is fixed) would never
    # actually be shown.
    def _show_cursor(cpu: CPU, mem: Memory) -> None:
        from sdl2 import SDL_DISABLE, SDL_ENABLE, SDL_ShowCursor
        b_show = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        previous = _state._cursor_shown
        SDL_ShowCursor(SDL_ENABLE if b_show else SDL_DISABLE)
        _state._cursor_shown = bool(b_show)
        cpu.regs[EAX] = 1 if previous else 0

    # [14] Reset(D3DPRESENT_PARAMETERS*)
    #
    # FIXED (2026-09-13): was a lying no-op that never read pPresentationParameters,
    # never resized the real window, and never recreated the swapchain -- so a
    # mode change after CreateDevice (the game's setvideomode takes this path
    # whenever DAT_6001c080 is 0, see this file's module docstring) left the
    # window and swapchain frozen at whatever CreateDevice originally set,
    # while the game rendered its next screen assuming the new BackBufferWidth/
    # Height. Confirmed live: the persona-select dialog rendered larger than
    # the still-640x480-native window, clipping "PLEASE SELECT FROM THE LIST
    # BELOW" and the persona list past the window's right/bottom edge.
    #
    # The render pass, graphics pipeline, descriptor set/layout/pool, sampler,
    # default texture and vertex buffer are all size- and format-independent
    # (viewport/scissor are VK_DYNAMIC_STATE, not baked into the pipeline --
    # see _pipeline.py's create_pipeline) so only the swapchain and its
    # per-image views/framebuffers need destroying and recreating here,
    # mirroring IDirect3D8::CreateDevice's own swapchain-creation block
    # (idirect3d8.py) at the new size.
    def _reset(cpu: CPU, mem: Memory) -> None:
        import vulkan as vk

        _state._viewport = None   # Reset restores the full-backbuffer viewport

        from tew.api.d3d8._pipeline import create_framebuffers, create_image_views

        pp_params = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        back_w = mem.read32(pp_params & 0xFFFFFFFF)       if pp_params else 0
        back_h = mem.read32((pp_params + 4) & 0xFFFFFFFF) if pp_params else 0
        logger.info("d3d8", f"IDirect3DDevice8::Reset back={back_w}x{back_h}")

        entry = window_manager.get_window(_state._vk_hwnd)
        if entry is None or entry.sdl_window is None:
            logger.error("d3d8",
                f"Reset: no SDL window found for stored hwnd=0x{_state._vk_hwnd:x} — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return
        sdl_window = entry.sdl_window

        try:
            vk.vkDeviceWaitIdle(_state._vk_device)

            for fb in _state._vk_framebuffers:
                vk.vkDestroyFramebuffer(_state._vk_device, fb, None)
            for view in _state._vk_image_views:
                vk.vkDestroyImageView(_state._vk_device, view, None)
            if _state._vk_swapchain is not None:
                _state._vk_fn_destroy_swapchain(_state._vk_device, _state._vk_swapchain, None)

            # Same WINDOW_SCALE upscale as CreateDevice (idirect3d8.py) --
            # the game's own coordinate math only ever sees the unscaled
            # logical size via _vk_logical_width/height.
            WINDOW_SCALE = int(os.environ.get("TEW_WINDOW_SCALE", "2"))
            _state._vk_logical_width  = back_w
            _state._vk_logical_height = back_h
            phys_w = back_w * WINDOW_SCALE
            phys_h = back_h * WINDOW_SCALE
            if back_w > 0 and back_h > 0:
                from sdl2 import SDL_SetWindowSize
                SDL_SetWindowSize(sdl_window, phys_w, phys_h)

            phys_dev = _state._vk_physical_devices[0]
            caps = vk_pump(lambda: _state._vk_fn_get_surface_caps(
                phys_dev, _state._vk_surface))
            w = caps.currentExtent.width
            h = caps.currentExtent.height
            if w == 0xFFFFFFFF:
                w = phys_w if phys_w > 0 else 800
                h = phys_h if phys_h > 0 else 600

            # Real mouse events report coordinates against the window's
            # actual (possibly compositor-clamped, see `w`/`h` above) size,
            # not the raw resize request -- record what the surface really
            # ended up at, or _to_logical_xy's scale would be wrong on a
            # clamped display.
            if back_w > 0 and back_h > 0:
                entry.logical_w, entry.logical_h = back_w, back_h
                entry.phys_w, entry.phys_h = w, h

            swapchain_ci = vk.VkSwapchainCreateInfoKHR(
                sType=vk.VK_STRUCTURE_TYPE_SWAPCHAIN_CREATE_INFO_KHR,
                surface=_state._vk_surface,
                minImageCount=2,
                imageFormat=_state._vk_swapchain_format,
                imageColorSpace=0,  # VK_COLOR_SPACE_SRGB_NONLINEAR_KHR
                imageExtent=vk.VkExtent2D(width=w, height=h),
                imageArrayLayers=1,
                imageUsage=(vk.VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT |
                            vk.VK_IMAGE_USAGE_TRANSFER_DST_BIT),
                imageSharingMode=vk.VK_SHARING_MODE_EXCLUSIVE,
                queueFamilyIndexCount=0,
                pQueueFamilyIndices=None,
                preTransform=0x00000001,  # VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR
                compositeAlpha=vk.VK_COMPOSITE_ALPHA_OPAQUE_BIT_KHR,
                presentMode=vk.VK_PRESENT_MODE_FIFO_KHR,
                clipped=vk.VK_TRUE,
                oldSwapchain=None,
            )
            _state._vk_swapchain = _state._vk_fn_create_swapchain(
                _state._vk_device, swapchain_ci, None)
            raw_imgs = _state._vk_fn_get_swapchain_images(
                _state._vk_device, _state._vk_swapchain)
            _state._vk_swapchain_images = list(raw_imgs)
            _state._vk_swapchain_width  = w
            _state._vk_swapchain_height = h

            _state._vk_image_views = create_image_views(
                _state._vk_device, _state._vk_swapchain_images, _state._vk_swapchain_format)
            _state._vk_framebuffers = create_framebuffers(
                _state._vk_device, _state._vk_render_pass, _state._vk_image_views, w, h)
        except Exception as exc:
            logger.error("d3d8", f"Reset: swapchain recreation failed: {exc!r} — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return

        # Frame-sync bookkeeping and cached surface objects all referred to
        # the now-destroyed swapchain/images -- real D3D8 requires the app to
        # release its D3DPOOL_DEFAULT resources (including render targets)
        # across Reset, so invalidating the cache is the correct behavior,
        # not just a safety net.
        _state._vk_current_image_idx = 0
        _state._vk_frame_submitted = False
        _state._vk_image_acquired = False
        _state._vk_swapchain_images_used = set()
        _state._vk_backbuffer_surface_obj = None
        _state._vk_depth_stencil_surface_obj = None

        logger.info("d3d8", f"Reset: swapchain recreated {w}x{h}")
        cpu.regs[EAX] = S_OK

    # [16] GetBackBuffer(UINT, D3DBACKBUFFER_TYPE, IDirect3DSurface8**)
    def _get_back_buffer(cpu: CPU, mem: Memory) -> None:
        # Real D3D8 AddRef's and returns the SAME back buffer every call, so
        # hand out the canonical surface (shared with GetRenderTarget) instead
        # of allocating a fresh width*height*4 surface per call: dx8z.dll
        # calls this repeatedly, and 51 fresh 1,920,000-byte surfaces
        # exhausted the D3D8 heap ~2 minutes into the test drive.
        pp_surface = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        obj = _state._vk_backbuffer_surface_obj
        if obj is None or obj not in _alloc_registry:
            # Report the game's own logical resolution, not the (possibly
            # WINDOW_SCALE-enlarged) physical swapchain -- see _state._vk_logical_width.
            w = _state._vk_logical_width  or 800
            h = _state._vk_logical_height or 600
            obj = _alloc_surface_obj(w, h, 0x16, mem, surface_origin("GetBackBuffer", cpu, mem))  # D3DFMT_X8R8G8B8 = 0x16
            _state._vk_backbuffer_surface_obj = obj
            _ref_counts[obj] = 2  # the device's own reference + the caller's
        else:
            _ref_counts[obj] = _ref_counts.get(obj, 1) + 1
        if pp_surface:
            mem.write32(pp_surface, obj)
        cpu.regs[EAX] = S_OK

    # [20] CreateTexture(W, H, Levels, Usage, Fmt, Pool, IDirect3DTexture8**)
    def _create_texture(cpu: CPU, mem: Memory) -> None:
        w          = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        h          = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        levels     = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        fmt        = mem.read32((cpu.regs[ESP] + 24) & 0xFFFFFFFF)
        pp_texture = mem.read32((cpu.regs[ESP] + 32) & 0xFFFFFFFF)
        tex = _alloc_texture_obj(w or 1, h or 1, fmt, levels, mem)
        if pp_texture:
            mem.write32(pp_texture, tex)
        cpu.regs[EAX] = S_OK

    # [21] CreateVolumeTexture(W, H, D, Levels, Usage, Fmt, Pool, IDirect3DVolumeTexture8**)
    def _create_volume_texture(cpu: CPU, mem: Memory) -> None:
        w          = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        h          = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        levels     = mem.read32((cpu.regs[ESP] + 20) & 0xFFFFFFFF)
        fmt        = mem.read32((cpu.regs[ESP] + 28) & 0xFFFFFFFF)
        pp_texture = mem.read32((cpu.regs[ESP] + 36) & 0xFFFFFFFF)
        if pp_texture:
            mem.write32(pp_texture, _alloc_texture_obj(w or 1, h or 1, fmt, levels, mem))
        cpu.regs[EAX] = S_OK

    # [22] CreateCubeTexture(EdgeLength, Levels, Usage, Fmt, Pool, IDirect3DCubeTexture8**)
    def _create_cube_texture(cpu: CPU, mem: Memory) -> None:
        edge       = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        levels     = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        fmt        = mem.read32((cpu.regs[ESP] + 20) & 0xFFFFFFFF)
        pp_texture = mem.read32((cpu.regs[ESP] + 28) & 0xFFFFFFFF)
        if pp_texture:
            mem.write32(pp_texture, _alloc_texture_obj(edge or 1, edge or 1, fmt, levels, mem))
        cpu.regs[EAX] = S_OK

    # [23] CreateVertexBuffer(Length, Usage, FVF, Pool, IDirect3DVertexBuffer8**)
    def _create_vertex_buffer(cpu: CPU, mem: Memory) -> None:
        length = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        pp_vb  = mem.read32((cpu.regs[ESP] + 24) & 0xFFFFFFFF)
        if pp_vb:
            mem.write32(pp_vb, _alloc_resource_obj(length or 4, mem))
        cpu.regs[EAX] = S_OK

    # [24] CreateIndexBuffer(Length, Usage, Fmt, Pool, IDirect3DIndexBuffer8**)
    def _create_index_buffer(cpu: CPU, mem: Memory) -> None:
        length = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        pp_ib  = mem.read32((cpu.regs[ESP] + 24) & 0xFFFFFFFF)
        if pp_ib:
            mem.write32(pp_ib, _alloc_resource_obj(length or 4, mem))
        cpu.regs[EAX] = S_OK

    # [25] CreateRenderTarget(W, H, Fmt, MultiSample, Lockable, IDirect3DSurface8**)
    def _create_render_target(cpu: CPU, mem: Memory) -> None:
        w       = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        h       = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        fmt     = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        pp_surf = mem.read32((cpu.regs[ESP] + 28) & 0xFFFFFFFF)
        if pp_surf:
            mem.write32(pp_surf, _alloc_surface_obj(w or 1, h or 1, fmt, mem, surface_origin("CreateRenderTarget", cpu, mem)))
        cpu.regs[EAX] = S_OK

    # [26] CreateDepthStencilSurface(W, H, Fmt, MultiSample, IDirect3DSurface8**)
    def _create_depth_stencil(cpu: CPU, mem: Memory) -> None:
        w       = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        h       = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        fmt     = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        pp_surf = mem.read32((cpu.regs[ESP] + 24) & 0xFFFFFFFF)
        if pp_surf:
            mem.write32(pp_surf, _alloc_surface_obj(w or 1, h or 1, fmt, mem, surface_origin("CreateDepthStencilSurface", cpu, mem)))
        cpu.regs[EAX] = S_OK

    # [27] CreateImageSurface(W, H, Fmt, IDirect3DSurface8**)
    def _create_image_surface(cpu: CPU, mem: Memory) -> None:
        w       = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        h       = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        fmt     = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        pp_surf = mem.read32((cpu.regs[ESP] + 20) & 0xFFFFFFFF)
        if pp_surf:
            mem.write32(pp_surf, _alloc_surface_obj(w or 1, h or 1, fmt, mem, surface_origin("CreateImageSurface", cpu, mem)))
        cpu.regs[EAX] = S_OK

    # [32] GetRenderTarget(IDirect3DSurface8**)
    def _get_render_target(cpu: CPU, mem: Memory) -> None:
        # FIXED: previously allocated a brand-new surface object on every
        # call. Real D3D8 AddRef's and returns the SAME underlying surface
        # every time -- the caller's matching Release() only drops their own
        # reference, since the device keeps its own internal one. Handing
        # out a fresh, independently-ref-counted object each call meant the
        # game's single, correct Release() immediately freed tew's only
        # copy of it, then handed the same heap address to an unrelated
        # later allocation -- confirmed live via a corrupted format field on
        # a still-in-use 1536x1248 surface. Now: create once, AddRef after.
        pp_surf = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        if _state._vk_backbuffer_surface_obj is None:
            w = _state._vk_logical_width  or 800
            h = _state._vk_logical_height or 600
            _state._vk_backbuffer_surface_obj = _alloc_surface_obj(w, h, 0x16, mem)
        else:
            obj = _state._vk_backbuffer_surface_obj
            _ref_counts[obj] = _ref_counts.get(obj, 1) + 1
        if pp_surf:
            mem.write32(pp_surf, _state._vk_backbuffer_surface_obj)
        cpu.regs[EAX] = S_OK

    # [33] GetDepthStencilSurface(IDirect3DSurface8**)
    def _get_depth_stencil(cpu: CPU, mem: Memory) -> None:
        # Same fix as _get_render_target -- see its comment.
        pp_surf = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        if _state._vk_depth_stencil_surface_obj is None:
            w = _state._vk_logical_width  or 800
            h = _state._vk_logical_height or 600
            _state._vk_depth_stencil_surface_obj = _alloc_surface_obj(w, h, 0x4F, mem)  # D3DFMT_D24S8 = 0x4F
        else:
            obj = _state._vk_depth_stencil_surface_obj
            _ref_counts[obj] = _ref_counts.get(obj, 1) + 1
        if pp_surf:
            mem.write32(pp_surf, _state._vk_depth_stencil_surface_obj)
        cpu.regs[EAX] = S_OK

    def _rebuild_swapchain() -> None:
        """Recreate the swapchain using the current surface extent."""
        import vulkan as vk

        phys_dev = _state._vk_physical_devices[0]
        caps = _state._vk_fn_get_surface_caps(phys_dev, _state._vk_surface)

        w = caps.currentExtent.width
        h = caps.currentExtent.height
        # 0xFFFFFFFF means driver wants us to pick; fall back to last known size
        if w == 0xFFFFFFFF:
            w = _state._vk_swapchain_width
            h = _state._vk_swapchain_height

        old_swapchain = _state._vk_swapchain
        swapchain_ci = vk.VkSwapchainCreateInfoKHR(
            sType=vk.VK_STRUCTURE_TYPE_SWAPCHAIN_CREATE_INFO_KHR,
            surface=_state._vk_surface,
            minImageCount=2,
            imageFormat=_state._vk_swapchain_format,
            imageColorSpace=0,   # VK_COLOR_SPACE_SRGB_NONLINEAR_KHR
            imageExtent=vk.VkExtent2D(width=w, height=h),
            imageArrayLayers=1,
            imageUsage=(vk.VK_IMAGE_USAGE_COLOR_ATTACHMENT_BIT |
                        vk.VK_IMAGE_USAGE_TRANSFER_DST_BIT),
            imageSharingMode=vk.VK_SHARING_MODE_EXCLUSIVE,
            queueFamilyIndexCount=0,
            pQueueFamilyIndices=None,
            preTransform=0x00000001,  # VK_SURFACE_TRANSFORM_IDENTITY_BIT_KHR
            compositeAlpha=vk.VK_COMPOSITE_ALPHA_OPAQUE_BIT_KHR,
            presentMode=vk.VK_PRESENT_MODE_FIFO_KHR,
            clipped=vk.VK_TRUE,
            oldSwapchain=old_swapchain,
        )
        new_swapchain = vk_pump(
            lambda: _state._vk_fn_create_swapchain(
                _state._vk_device, swapchain_ci, None))

        _state._vk_fn_destroy_swapchain(_state._vk_device, old_swapchain, None)

        raw_imgs = _state._vk_fn_get_swapchain_images(
            _state._vk_device, new_swapchain)
        _state._vk_swapchain        = new_swapchain
        _state._vk_swapchain_images = list(raw_imgs)
        _state._vk_swapchain_width  = w
        _state._vk_swapchain_height = h
        _state._vk_swapchain_images_used.clear()
        logger.info("d3d8",
            f"_rebuild_swapchain: {w}x{h} images={len(_state._vk_swapchain_images)}")

    # [34] BeginScene()
    # Waits for the previous frame fence, acquires the next swapchain image, and
    # opens the command buffer.  Transitions the image to TRANSFER_DST_OPTIMAL so
    # Clear can vkCmdClearColorImage without an additional barrier.
    #
    # FIXED (2026-09-05): the real game calls BeginScene/EndScene multiple times
    # per logical frame (confirmed live: ~18 BeginScene calls per real Present,
    # e.g. once per widget draw batch), not once. This function used to
    # unconditionally vkResetCommandBuffer + reacquire + re-transition on EVERY
    # call, which discarded every prior BeginScene/EndScene bracket's recorded
    # (but not yet submitted -- vkQueueSubmit only happens in Present) draw
    # commands each time a new one started. Only ~1 in 18 scenes' content ever
    # reached the screen; the rest were silently wiped, producing a black
    # screen despite the game correctly loading and drawing its entire GUI.
    # Fix: only do the acquire/reset/transition/begin-render-pass sequence when
    # genuinely starting a new frame (no image currently acquired). If already
    # mid-frame (continuing to accumulate draws before the eventual Present),
    # this is a no-op -- the command buffer and render pass are already open
    # and recording from the earlier BeginScene call in this same frame.
    def _begin_scene(cpu: CPU, mem: Memory) -> None:
        import vulkan as vk

        if _state._vk_device is None:
            logger.error("d3d8", "BeginScene: device not initialised — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return

        _ret_eip = mem.read32(cpu.regs[ESP] & 0xFFFFFFFF)
        logger.debug("d3d8", f"BeginScene: ENTER called_from=0x{_ret_eip:08x}")

        if _state._vk_image_acquired:
            # Continuing the same unpresented frame -- command buffer and
            # render pass are already open and recording. Do nothing.
            logger.debug("d3d8",
                f"BeginScene: OK (continuing frame) image_idx={_state._vk_current_image_idx}")
            cpu.regs[EAX] = S_OK
            return

        def _wait_and_acquire():
            # vkWaitForFences can call wl_display_roundtrip on Mesa/Wayland WSI;
            # run on background thread so the main thread keeps pumping SDL events.
            # Only wait if a frame was actually submitted (Present called); D3D8
            # allows BeginScene/EndScene without Present, which leaves the fence
            # unsignaled — waiting on it would deadlock.
            if _state._vk_frame_submitted:
                vk.vkWaitForFences(
                    _state._vk_device, 1, [_state._vk_in_flight],
                    vk.VK_TRUE, 0xFFFFFFFFFFFFFFFF)
                vk.vkResetFences(_state._vk_device, 1, [_state._vk_in_flight])
                _state._vk_frame_submitted = False
            # Re-use existing acquired image if Present was never called; calling
            # AcquireNextImage again would leave _vk_image_available signaled twice
            # and miscount against the swapchain's available image count.
            if _state._vk_image_acquired:
                return _state._vk_current_image_idx
            idx = _state._vk_fn_acquire_next_image(
                _state._vk_device, _state._vk_swapchain,
                0xFFFFFFFFFFFFFFFF, _state._vk_image_available, None)
            _state._vk_image_acquired = True
            return idx

        try:
            try:
                idx = vk_pump(_wait_and_acquire)
            except Exception as acq_exc:
                if "OutOfDate" in type(acq_exc).__name__:
                    logger.info("d3d8", "BeginScene: swapchain out-of-date, rebuilding")
                    _rebuild_swapchain()
                    idx = vk_pump(_wait_and_acquire)
                else:
                    raise
            _state._vk_current_image_idx = int(idx)
            _state._vk_vertex_cursor = 0

            vk.vkResetCommandBuffer(_state._vk_cmd_buf, 0)
            begin_info = vk.VkCommandBufferBeginInfo(
                sType=vk.VK_STRUCTURE_TYPE_COMMAND_BUFFER_BEGIN_INFO,
                flags=vk.VK_COMMAND_BUFFER_USAGE_ONE_TIME_SUBMIT_BIT,
            )
            vk.vkBeginCommandBuffer(_state._vk_cmd_buf, begin_info)

            # Transition swapchain image to TRANSFER_DST_OPTIMAL. oldLayout is
            # UNDEFINED only the first time this image index is ever used --
            # a real "discard prior content" hint in Vulkan, wrong for every
            # later re-acquire since D3D8's Clear() (not a frame boundary) is
            # what's supposed to erase backbuffer content. See
            # _state._vk_swapchain_images_used's docstring.
            image = _state._vk_swapchain_images[_state._vk_current_image_idx]
            subresource = vk.VkImageSubresourceRange(
                aspectMask=vk.VK_IMAGE_ASPECT_COLOR_BIT,
                baseMipLevel=0, levelCount=1,
                baseArrayLayer=0, layerCount=1,
            )
            already_used = _state._vk_current_image_idx in _state._vk_swapchain_images_used
            _state._vk_swapchain_images_used.add(_state._vk_current_image_idx)
            barrier = vk.VkImageMemoryBarrier(
                sType=vk.VK_STRUCTURE_TYPE_IMAGE_MEMORY_BARRIER,
                srcAccessMask=0,
                dstAccessMask=vk.VK_ACCESS_TRANSFER_WRITE_BIT,
                oldLayout=(vk.VK_IMAGE_LAYOUT_PRESENT_SRC_KHR if already_used
                           else vk.VK_IMAGE_LAYOUT_UNDEFINED),
                newLayout=vk.VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL,
                srcQueueFamilyIndex=vk.VK_QUEUE_FAMILY_IGNORED,
                dstQueueFamilyIndex=vk.VK_QUEUE_FAMILY_IGNORED,
                image=image,
                subresourceRange=subresource,
            )
            vk.vkCmdPipelineBarrier(
                _state._vk_cmd_buf,
                vk.VK_PIPELINE_STAGE_TOP_OF_PIPE_BIT,
                vk.VK_PIPELINE_STAGE_TRANSFER_BIT,
                0, 0, None, 0, None, 1, [barrier],
            )
        except Exception as exc:
            logger.error("d3d8",
                f"BeginScene failed: {type(exc).__name__}: {exc!r} — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return

        # Transition TRANSFER_DST_OPTIMAL → COLOR_ATTACHMENT_OPTIMAL so the
        # render pass (loadOp=LOAD, initialLayout=COLOR_ATTACHMENT_OPTIMAL) can
        # draw on top of the cleared background.
        try:
            image = _state._vk_swapchain_images[_state._vk_current_image_idx]
            subresource = vk.VkImageSubresourceRange(
                aspectMask=vk.VK_IMAGE_ASPECT_COLOR_BIT,
                baseMipLevel=0, levelCount=1,
                baseArrayLayer=0, layerCount=1,
            )
            to_ca_barrier = vk.VkImageMemoryBarrier(
                sType=vk.VK_STRUCTURE_TYPE_IMAGE_MEMORY_BARRIER,
                srcAccessMask=vk.VK_ACCESS_TRANSFER_WRITE_BIT,
                dstAccessMask=vk.VK_ACCESS_COLOR_ATTACHMENT_WRITE_BIT,
                oldLayout=vk.VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL,
                newLayout=vk.VK_IMAGE_LAYOUT_COLOR_ATTACHMENT_OPTIMAL,
                srcQueueFamilyIndex=vk.VK_QUEUE_FAMILY_IGNORED,
                dstQueueFamilyIndex=vk.VK_QUEUE_FAMILY_IGNORED,
                image=image,
                subresourceRange=subresource,
            )
            vk.vkCmdPipelineBarrier(
                _state._vk_cmd_buf,
                vk.VK_PIPELINE_STAGE_TRANSFER_BIT,
                vk.VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT,
                0, 0, None, 0, None, 1, [to_ca_barrier],
            )

            # Begin render pass so Draw* commands can record into the framebuffer
            if _state._vk_render_pass is not None:
                fb = _state._vk_framebuffers[_state._vk_current_image_idx]
                rp_begin = vk.VkRenderPassBeginInfo(
                    sType=vk.VK_STRUCTURE_TYPE_RENDER_PASS_BEGIN_INFO,
                    renderPass=_state._vk_render_pass,
                    framebuffer=fb,
                    renderArea=vk.VkRect2D(
                        vk.VkOffset2D(0, 0),
                        vk.VkExtent2D(_state._vk_swapchain_width,
                                      _state._vk_swapchain_height)),
                    clearValueCount=0,
                )
                vk.vkCmdBeginRenderPass(
                    _state._vk_cmd_buf, rp_begin,
                    vk.VK_SUBPASS_CONTENTS_INLINE)
                _state._vk_in_render_pass = True
        except Exception as exc:
            logger.error("d3d8",
                f"BeginScene: render pass setup failed: {exc} — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return

        logger.debug("d3d8",
            f"BeginScene: OK image_idx={_state._vk_current_image_idx}")
        cpu.regs[EAX] = S_OK

    # [35] EndScene()
    #
    # FIXED (2026-09-05): previously ended the render pass and command buffer
    # here, every call. Since vkQueueSubmit only happens in Present, and the
    # real game calls BeginScene/EndScene multiple times per logical frame
    # (see _begin_scene's comment), ending the render pass here left the
    # swapchain image in PRESENT_SRC_KHR (the render pass's own finalLayout)
    # while the NEXT BeginScene's render pass still assumed the image was in
    # COLOR_ATTACHMENT_OPTIMAL (its initialLayout) -- a real layout mismatch,
    # on top of throwing away every earlier bracket's recorded draws. Real
    # finalization (ending the render pass, ending the command buffer) now
    # happens exactly once per frame, in Present, right before submission --
    # see _finalize_frame_for_present. EndScene itself no longer needs to do
    # anything beyond the existing device-initialized check.
    def _end_scene(cpu: CPU, mem: Memory) -> None:
        if _state._vk_device is None:
            logger.error("d3d8", "EndScene: device not initialised — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return

        logger.debug("d3d8", "EndScene: OK")
        cpu.regs[EAX] = S_OK

    def _finalize_frame_for_present(cpu: CPU, mem: Memory) -> None:
        """Ends the render pass (or applies the manual fallback barrier) and
        the command buffer -- run once per frame, from Present, right before
        vkQueueSubmit. See _begin_scene/_end_scene comments for why this
        moved out of EndScene."""
        import vulkan as vk

        if _state._vk_in_render_pass:
            vk.vkCmdEndRenderPass(_state._vk_cmd_buf)
            _state._vk_in_render_pass = False
        else:
            # Fallback: manual barrier if render pass not yet ready
            image = _state._vk_swapchain_images[_state._vk_current_image_idx]
            subresource = vk.VkImageSubresourceRange(
                aspectMask=vk.VK_IMAGE_ASPECT_COLOR_BIT,
                baseMipLevel=0, levelCount=1,
                baseArrayLayer=0, layerCount=1,
            )
            barrier = vk.VkImageMemoryBarrier(
                sType=vk.VK_STRUCTURE_TYPE_IMAGE_MEMORY_BARRIER,
                srcAccessMask=vk.VK_ACCESS_TRANSFER_WRITE_BIT,
                dstAccessMask=0,
                oldLayout=vk.VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL,
                newLayout=vk.VK_IMAGE_LAYOUT_PRESENT_SRC_KHR,
                srcQueueFamilyIndex=vk.VK_QUEUE_FAMILY_IGNORED,
                dstQueueFamilyIndex=vk.VK_QUEUE_FAMILY_IGNORED,
                image=image,
                subresourceRange=subresource,
            )
            vk.vkCmdPipelineBarrier(
                _state._vk_cmd_buf,
                vk.VK_PIPELINE_STAGE_TRANSFER_BIT,
                vk.VK_PIPELINE_STAGE_BOTTOM_OF_PIPE_BIT,
                0, 0, None, 0, None, 1, [barrier],
            )
        vk.vkEndCommandBuffer(_state._vk_cmd_buf)

    # [36] Clear(Count, pRects, Flags, Color, Z, Stencil)
    # Stack (this at ESP+4):
    #   ESP+8:  Count
    #   ESP+12: pRects
    #   ESP+16: Flags
    #   ESP+20: Color (D3DCOLOR = 0xAARRGGBB)
    #   ESP+24: Z
    #   ESP+28: Stencil
    def _clear(cpu: CPU, mem: Memory) -> None:
        import vulkan as vk

        if _state._vk_device is None:
            logger.error("d3d8", "Clear: device not initialised — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return

        flags = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        D3DCLEAR_TARGET = 0x00000001
        if not (flags & D3DCLEAR_TARGET):
            cpu.regs[EAX] = S_OK
            return

        argb  = mem.read32((cpu.regs[ESP] + 20) & 0xFFFFFFFF)
        n_rects = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        p_rects = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        # D3D clears only the intersection of the viewport and the supplied
        # rects (all of the viewport if none). A camera pass drawing into a
        # sub-viewport (MCAM_CLEARZ) must not wipe the rest of the frame.
        vx, vy, vw, vh = _viewport_rect_px()
        sx = _state._vk_swapchain_width / float(_state._vk_logical_width or _state._vk_swapchain_width)
        sy = _state._vk_swapchain_height / float(_state._vk_logical_height or _state._vk_swapchain_height)
        regions: list[tuple[int, int, int, int]] = []
        if n_rects and p_rects:
            for i in range(n_rects):
                x1, y1, x2, y2 = (mem.read32((p_rects + i * 16 + o) & 0xFFFFFFFF) for o in (0, 4, 8, 12))
                rx0, ry0 = max(vx, int(x1 * sx)), max(vy, int(y1 * sy))
                rx1, ry1 = min(vx + vw, int(round(x2 * sx))), min(vy + vh, int(round(y2 * sy)))
                if rx1 > rx0 and ry1 > ry0:
                    regions.append((rx0, ry0, rx1 - rx0, ry1 - ry0))
        else:
            regions.append((vx, vy, vw, vh))
        full = (0, 0, _state._vk_swapchain_width, _state._vk_swapchain_height)
        if not regions:
            cpu.regs[EAX] = S_OK
            return
        a = ((argb >> 24) & 0xFF) / 255.0
        r = ((argb >> 16) & 0xFF) / 255.0
        g = ((argb >>  8) & 0xFF) / 255.0
        b = ( argb        & 0xFF) / 255.0

        try:
            clear_color = vk.VkClearColorValue(float32=[r, g, b, a])
            if _state._vk_in_render_pass:
                # Inside a render pass: use vkCmdClearAttachments
                clear_attach = vk.VkClearAttachment(
                    aspectMask=vk.VK_IMAGE_ASPECT_COLOR_BIT,
                    colorAttachment=0,
                    clearValue=vk.VkClearValue(color=clear_color),
                )
                clear_rects = [
                    vk.VkClearRect(
                        rect=vk.VkRect2D(vk.VkOffset2D(x, y), vk.VkExtent2D(w, h)),
                        baseArrayLayer=0, layerCount=1)
                    for (x, y, w, h) in regions]
                vk.vkCmdClearAttachments(_state._vk_cmd_buf,
                                         1, [clear_attach], len(clear_rects), clear_rects)
            elif regions != [full]:
                # vkCmdClearColorImage can't take a sub-rect, and no render
                # pass is open to use vkCmdClearAttachments in.
                logger.error("d3d8",
                    f"Clear: partial clear {regions} outside BeginScene is not supported "
                    "-- skipped")
            else:
                image = _state._vk_swapchain_images[_state._vk_current_image_idx]
                subresource = vk.VkImageSubresourceRange(
                    aspectMask=vk.VK_IMAGE_ASPECT_COLOR_BIT,
                    baseMipLevel=0, levelCount=1,
                    baseArrayLayer=0, layerCount=1,
                )
                vk.vkCmdClearColorImage(
                    _state._vk_cmd_buf,
                    image,
                    vk.VK_IMAGE_LAYOUT_TRANSFER_DST_OPTIMAL,
                    clear_color,
                    1, [subresource],
                )
        except Exception as exc:
            logger.error("d3d8", f"Clear failed: {exc} — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return

        logger.debug("d3d8",
            f"Clear: ARGB=0x{argb:08x} rgba=({r:.2f},{g:.2f},{b:.2f},{a:.2f}) image_idx={_state._vk_current_image_idx}")
        cpu.regs[EAX] = S_OK

    # [15] Present(pSrc, pDest, hWnd, pRegion)
    # Submits the command buffer and presents the current swapchain image.
    # Finalizes the frame (ends render pass + command buffer -- see
    # _finalize_frame_for_present) before submitting, since EndScene no
    # longer does that itself (a logical frame may span multiple
    # BeginScene/EndScene brackets before the real Present call).
    def _present(cpu: CPU, mem: Memory) -> None:
        import vulkan as vk

        if _state._vk_device is None:
            logger.error("d3d8", "Present: device not initialised — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return

        logger.debug("d3d8", "Present: ENTER")
        try:
            _finalize_frame_for_present(cpu, mem)
            submit_info = vk.VkSubmitInfo(
                sType=vk.VK_STRUCTURE_TYPE_SUBMIT_INFO,
                waitSemaphoreCount=1,
                pWaitSemaphores=[_state._vk_image_available],
                pWaitDstStageMask=[
                    vk.VK_PIPELINE_STAGE_COLOR_ATTACHMENT_OUTPUT_BIT],
                commandBufferCount=1,
                pCommandBuffers=[_state._vk_cmd_buf],
                signalSemaphoreCount=1,
                pSignalSemaphores=[_state._vk_render_done],
            )
            vk.vkQueueSubmit(
                _state._vk_graphics_queue, 1, [submit_info],
                _state._vk_in_flight)
            _state._vk_frame_submitted = True

            present_info = vk.VkPresentInfoKHR(
                sType=vk.VK_STRUCTURE_TYPE_PRESENT_INFO_KHR,
                waitSemaphoreCount=1,
                pWaitSemaphores=[_state._vk_render_done],
                swapchainCount=1,
                pSwapchains=[_state._vk_swapchain],
                pImageIndices=[_state._vk_current_image_idx],
            )
            vk_pump(lambda: _state._vk_fn_queue_present(
                _state._vk_present_queue, present_info))
            _state._vk_image_acquired = False
        except Exception as exc:
            if "OutOfDate" in type(exc).__name__ or "Suboptimal" in type(exc).__name__:
                logger.info("d3d8", "Present: swapchain out-of-date, rebuilding")
                _rebuild_swapchain()
                _state._vk_image_acquired = False
                cpu.regs[EAX] = S_OK
                return
            logger.error("d3d8", f"Present failed: {type(exc).__name__} — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return

        logger.debug("d3d8",
            f"Present: OK image_idx={_state._vk_current_image_idx}")
        cpu.regs[EAX] = S_OK


    # [51] GetRenderState(State, DWORD* pValue)
    def _get_render_state(cpu: CPU, mem: Memory) -> None:
        state = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        p_val = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        if p_val:
            mem.write32(p_val, _state._render_states.get(state, _RS_DEFAULTS.get(state, 0)))
        cpu.regs[EAX] = S_OK

    # [53] EndStateBlock(DWORD* pToken)
    def _end_state_block(cpu: CPU, mem: Memory) -> None:
        p_token = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        if p_token:
            mem.write32(p_token, 0xD3D50001)
        cpu.regs[EAX] = S_OK

    # [57] CreateStateBlock(Type, DWORD* pToken)
    def _create_state_block(cpu: CPU, mem: Memory) -> None:
        p_token = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        if p_token:
            mem.write32(p_token, 0xD3D50002)
        cpu.regs[EAX] = S_OK

    # [60] GetTexture(Stage, IDirect3DBaseTexture8** ppTexture)
    def _get_texture(cpu: CPU, mem: Memory) -> None:
        stage  = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        pp_tex = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        tex = _state._bound_textures.get(stage, 0)
        if tex:
            _ref_counts[tex] = _ref_counts.get(tex, 1) + 1
        if pp_tex:
            mem.write32(pp_tex, tex)
        cpu.regs[EAX] = S_OK

    # [61] SetTexture(Stage, IDirect3DBaseTexture8* pTexture)
    def _set_texture(cpu: CPU, mem: Memory) -> None:
        stage = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        tex   = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        prev = _state._bound_textures.get(stage, 0)
        if prev and prev != tex:
            _dec_ref_and_maybe_free(prev)
        if tex:
            _ref_counts[tex] = _ref_counts.get(tex, 1) + 1
        _state._bound_textures[stage] = tex
        # No GPU-side work here: which descriptor set to bind for stage 0 is
        # resolved per-draw in DrawPrimitive, at command-buffer record time.
        # A single shared descriptor set mutated here would be rewritten by
        # every later SetTexture() in the same not-yet-submitted frame,
        # so every draw would end up sampling whichever texture was bound
        # last -- see _pipeline.py's docstring on _MAX_TEXTURE_DESCRIPTOR_SETS.
        cpu.regs[EAX] = S_OK

    # [62] GetTextureStageState(Stage, Type, DWORD* pValue)
    def _get_texture_stage_state(cpu: CPU, mem: Memory) -> None:
        stage = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        typ   = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        p_val = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        if p_val:
            mem.write32(p_val, _state._texture_stage_state.get((stage, typ), 0))
        cpu.regs[EAX] = S_OK

    # [63] SetTextureStageState(Stage, Type, DWORD Value)
    def _set_texture_stage_state(cpu: CPU, mem: Memory) -> None:
        stage = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        typ   = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        value = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        _state._texture_stage_state[(stage, typ)] = value
        cpu.regs[EAX] = S_OK

    # [64] ValidateDevice(DWORD* pNumPasses)
    def _validate_device(cpu: CPU, mem: Memory) -> None:
        p_passes = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        if p_passes:
            mem.write32(p_passes, 1)
        cpu.regs[EAX] = S_OK


    # [75] CreateVertexShader(pDecl, pFunction, DWORD* pHandle, Usage)
    def _create_vertex_shader(cpu: CPU, mem: Memory) -> None:
        p_handle = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        if p_handle:
            mem.write32(p_handle, 0xD3D30001)
        cpu.regs[EAX] = S_OK

    # [77] GetVertexShader(DWORD* pHandle)
    def _get_vertex_shader(cpu: CPU, mem: Memory) -> None:
        p_handle = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        if p_handle:
            mem.write32(p_handle, 0xD3D30001)
        cpu.regs[EAX] = S_OK

    # [84] GetStreamSource(StreamNum, IDirect3DVertexBuffer8**, UINT* pStride)
    def _get_stream_source(cpu: CPU, mem: Memory) -> None:
        pp_vb = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        if pp_vb:
            mem.write32(pp_vb, 0)
        cpu.regs[EAX] = S_OK

    # [87] CreatePixelShader(pFunction, DWORD* pHandle)
    def _create_pixel_shader(cpu: CPU, mem: Memory) -> None:
        p_handle = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        if p_handle:
            mem.write32(p_handle, 0xD3D40001)
        cpu.regs[EAX] = S_OK

    # [89] GetPixelShader(DWORD* pHandle)
    def _get_pixel_shader(cpu: CPU, mem: Memory) -> None:
        p_handle = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        if p_handle:
            mem.write32(p_handle, 0xD3D40001)
        cpu.regs[EAX] = S_OK

    dev = [0] * 97

    dev[0]  = _com_stub(stubs, "d3d8dev", "Dev::QueryInterface",
                lambda cpu, mem: _set_eax(cpu, 0x80004002), 8, memory, D3DDEV_OBJ)
    dev[1]  = _uint("Dev::AddRef",  0, 1)
    dev[2]  = _uint("Dev::Release", 0, 0)
    dev[3]  = _ok  ("Dev::TestCooperativeLevel",        0)
    dev[4]  = _uint("Dev::GetAvailableTextureMem",      0, 128 * 1024 * 1024)
    dev[5]  = _ok  ("Dev::ResourceManagerDiscardBytes", 4)
    dev[6]  = _com_stub(stubs, "d3d8dev", "Dev::GetDirect3D",
                _get_direct3d, 4, memory, D3DDEV_OBJ)
    dev[7]  = _com_stub(stubs, "d3d8dev", "Dev::GetDeviceCaps",
                _get_device_caps, 4, memory, D3DDEV_OBJ)
    dev[8]  = _com_stub(stubs, "d3d8dev", "Dev::GetDisplayMode",
                _get_display_mode, 4, memory, D3DDEV_OBJ)
    dev[9]  = _com_stub(stubs, "d3d8dev", "Dev::GetCreationParameters",
                _get_creation_params, 4, memory, D3DDEV_OBJ)
    dev[10] = _com_stub(stubs, "d3d8dev", "Dev::SetCursorProperties",
                _set_cursor_properties, 12, memory, D3DDEV_OBJ)
    dev[11] = _void("Dev::SetCursorPosition",         12)
    dev[12] = _com_stub(stubs, "d3d8dev", "Dev::ShowCursor",
                _show_cursor, 4, memory, D3DDEV_OBJ)
    dev[13] = _ok  ("Dev::CreateAdditionalSwapChain",  8)
    dev[14] = _com_stub(stubs, "d3d8dev", "Dev::Reset",   _reset,   4, memory, D3DDEV_OBJ)
    dev[15] = _com_stub(stubs, "d3d8dev", "Dev::Present",
                _present, 16, memory, D3DDEV_OBJ)
    dev[16] = _com_stub(stubs, "d3d8dev", "Dev::GetBackBuffer",
                _get_back_buffer, 12, memory, D3DDEV_OBJ)
    dev[17] = _ok  ("Dev::GetRasterStatus",   4)
    dev[18] = _void("Dev::SetGammaRamp",      8)
    dev[19] = _void("Dev::GetGammaRamp",      4)
    dev[20] = _com_stub(stubs, "d3d8dev", "Dev::CreateTexture",
                _create_texture, 28, memory, D3DDEV_OBJ)
    dev[21] = _com_stub(stubs, "d3d8dev", "Dev::CreateVolumeTexture",
                _create_volume_texture, 32, memory, D3DDEV_OBJ)
    dev[22] = _com_stub(stubs, "d3d8dev", "Dev::CreateCubeTexture",
                _create_cube_texture, 24, memory, D3DDEV_OBJ)
    dev[23] = _com_stub(stubs, "d3d8dev", "Dev::CreateVertexBuffer",
                _create_vertex_buffer, 20, memory, D3DDEV_OBJ)
    dev[24] = _com_stub(stubs, "d3d8dev", "Dev::CreateIndexBuffer",
                _create_index_buffer, 20, memory, D3DDEV_OBJ)
    dev[25] = _com_stub(stubs, "d3d8dev", "Dev::CreateRenderTarget",
                _create_render_target, 24, memory, D3DDEV_OBJ)
    dev[26] = _com_stub(stubs, "d3d8dev", "Dev::CreateDepthStencilSurface",
                _create_depth_stencil, 20, memory, D3DDEV_OBJ)
    dev[27] = _com_stub(stubs, "d3d8dev", "Dev::CreateImageSurface",
                _create_image_surface, 16, memory, D3DDEV_OBJ)
    dev[28] = _ok  ("Dev::CopyRects",     20)
    dev[29] = _ok  ("Dev::UpdateTexture",  8)
    dev[30] = _com_stub(stubs, "d3d8dev", "Dev::GetFrontBuffer",
                lambda cpu, mem: _set_eax(cpu, S_OK), 4, memory, D3DDEV_OBJ)
    dev[31] = _ok  ("Dev::SetRenderTarget", 8)
    dev[32] = _com_stub(stubs, "d3d8dev", "Dev::GetRenderTarget",
                _get_render_target, 4, memory, D3DDEV_OBJ)
    dev[33] = _com_stub(stubs, "d3d8dev", "Dev::GetDepthStencilSurface",
                _get_depth_stencil, 4, memory, D3DDEV_OBJ)
    dev[34] = _com_stub(stubs, "d3d8dev", "Dev::BeginScene",
                _begin_scene, 0, memory, D3DDEV_OBJ)
    dev[35] = _com_stub(stubs, "d3d8dev", "Dev::EndScene",
                _end_scene,   0, memory, D3DDEV_OBJ)
    dev[36] = _com_stub(stubs, "d3d8dev", "Dev::Clear",
                _clear,      24, memory, D3DDEV_OBJ)
    dev[37] = _ok  ("Dev::SetTransform",      8)
    dev[38] = _ok  ("Dev::GetTransform",      8)
    dev[39] = _ok  ("Dev::MultiplyTransform",  8)
    # [40] SetViewport(D3DVIEWPORT8*): X, Y, Width, Height, MinZ, MaxZ
    def _set_viewport(cpu: CPU, mem: Memory) -> None:
        p = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        if not p:
            logger.error("d3d8", "SetViewport: NULL pointer")
            cpu.regs[EAX] = 0x8876086C  # D3DERR_INVALIDCALL
            return
        _state._viewport = tuple(mem.read32((p + 4 * i) & 0xFFFFFFFF) for i in range(4))
        cpu.regs[EAX] = S_OK
    dev[40] = _com_stub(stubs, "d3d8dev", "Dev::SetViewport",
                _set_viewport, 4, memory, D3DDEV_OBJ)
    dev[41] = _ok  ("Dev::GetViewport",        4)
    dev[42] = _ok  ("Dev::SetMaterial",        4)
    dev[43] = _ok  ("Dev::GetMaterial",        4)
    dev[44] = _ok  ("Dev::SetLight",           8)
    dev[45] = _ok  ("Dev::GetLight",           8)
    dev[46] = _ok  ("Dev::LightEnable",        8)
    dev[47] = _ok  ("Dev::GetLightEnable",     8)
    dev[48] = _ok  ("Dev::SetClipPlane",       8)
    dev[49] = _ok  ("Dev::GetClipPlane",       8)
    # [50] SetRenderState(State, Value). Only the blend states (ALPHABLENDENABLE,
    # SRCBLEND, DESTBLEND) affect rendering so far -- see _current_pipeline;
    # every value is stored so GetRenderState returns what the game set.
    def _set_render_state(cpu: CPU, mem: Memory) -> None:
        state = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        value = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        _state._render_states[state] = value
        _set_eax(cpu, S_OK)
    dev[50] = _com_stub(stubs, "d3d8dev", "Dev::SetRenderState",
                _set_render_state, 8, memory, D3DDEV_OBJ)
    dev[51] = _com_stub(stubs, "d3d8dev", "Dev::GetRenderState",
                _get_render_state, 8, memory, D3DDEV_OBJ)
    dev[52] = _ok  ("Dev::BeginStateBlock", 0)
    dev[53] = _com_stub(stubs, "d3d8dev", "Dev::EndStateBlock",
                _end_state_block, 4, memory, D3DDEV_OBJ)
    dev[54] = _ok  ("Dev::ApplyStateBlock",   4)
    dev[55] = _ok  ("Dev::CaptureStateBlock", 4)
    dev[56] = _ok  ("Dev::DeleteStateBlock",  4)
    dev[57] = _com_stub(stubs, "d3d8dev", "Dev::CreateStateBlock",
                _create_state_block, 8, memory, D3DDEV_OBJ)
    dev[58] = _ok  ("Dev::SetClipStatus", 4)
    dev[59] = _ok  ("Dev::GetClipStatus", 4)
    dev[60] = _com_stub(stubs, "d3d8dev", "Dev::GetTexture",
                _get_texture, 8, memory, D3DDEV_OBJ)
    dev[61] = _com_stub(stubs, "d3d8dev", "Dev::SetTexture",
                _set_texture, 8, memory, D3DDEV_OBJ)
    dev[62] = _com_stub(stubs, "d3d8dev", "Dev::GetTextureStageState",
                _get_texture_stage_state, 12, memory, D3DDEV_OBJ)
    dev[63] = _com_stub(stubs, "d3d8dev", "Dev::SetTextureStageState",
                _set_texture_stage_state, 12, memory, D3DDEV_OBJ)
    dev[64] = _com_stub(stubs, "d3d8dev", "Dev::ValidateDevice",
                _validate_device, 4, memory, D3DDEV_OBJ)
    dev[65] = _ok  ("Dev::GetInfo",                   12)
    dev[66] = _ok  ("Dev::SetPaletteEntries",          8)
    dev[67] = _ok  ("Dev::GetPaletteEntries",          8)
    dev[68] = _ok  ("Dev::SetCurrentTexturePalette",   4)
    dev[69] = _ok  ("Dev::GetCurrentTexturePalette",   4)
    def _fvf_layout(fvf: int) -> tuple[int | None, int]:
        """Return (diffuse_byte_offset_or_None, uv_byte_offset_or_None) for the
        given D3DFVF flags, assuming pre-transformed D3DFVF_XYZRHW position
        (16 bytes: X,Y,Z,RHW) -- the only position format DrawPrimitive has
        ever actually seen from the real game so far (UI/font quads use
        screen-space pre-transformed vertices, not object-space + a matrix
        pipeline tew doesn't implement). Normal/XYZ-only vertices would need a
        different base offset; not yet observed in practice, so not handled.
        """
        D3DFVF_DIFFUSE  = 0x040
        D3DFVF_SPECULAR = 0x080
        D3DFVF_TEXCOUNT_MASK = 0xF00
        offset = 16
        diffuse_off = None
        uv_off = None
        if fvf & D3DFVF_DIFFUSE:
            diffuse_off = offset
            offset += 4
        if fvf & D3DFVF_SPECULAR:
            offset += 4
        if (fvf & D3DFVF_TEXCOUNT_MASK) != 0:
            uv_off = offset
        return diffuse_off, uv_off

    # [70] DrawPrimitive(PrimitiveType, StartVertex, PrimitiveCount)
    def _draw_primitive(cpu: CPU, mem: Memory) -> None:
        prim_type  = mem.read32((cpu.regs[ESP] + 8)  & 0xFFFFFFFF)
        start_vert = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        prim_count = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)

        if _state._vk_pipeline is None or _state._vk_vertex_mapped_ptr is None:
            logger.error("d3d8", "DrawPrimitive: pipeline not ready — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return

        vert_indices = _get_vertex_indices(prim_type, prim_count)
        if vert_indices is None:
            logger.warn("d3d8",
                f"DrawPrimitive: unsupported PrimType={prim_type}, "
                f"PrimCount={prim_count}, StartVertex={start_vert} -- skipping")
            cpu.regs[EAX] = S_OK
            return

        if not vert_indices:
            cpu.regs[EAX] = S_OK
            return

        if _state._draw_stream_stride == 0 or _state._draw_stream_ptr == 0:
            logger.warn("d3d8", "DrawPrimitive: no stream source set, skipping")
            cpu.regs[EAX] = S_OK
            return

        import math
        import vulkan as vk

        stride  = _state._draw_stream_stride
        src_off = _state._draw_stream_ptr + start_vert * stride
        # Normalize against the game's own logical resolution, not the
        # (possibly WINDOW_SCALE-enlarged) physical swapchain -- the game
        # computed these screen-space coordinates assuming its requested
        # D3DPRESENT_PARAMETERS resolution. The Vulkan viewport (set from
        # the physical swapchain size below) stretches the resulting NDC
        # space to fill the larger real framebuffer.
        vp_w    = float(_state._vk_logical_width  or 1)
        vp_h    = float(_state._vk_logical_height or 1)

        diffuse_off, uv_off = _fvf_layout(_state._draw_vertex_fvf)
        flat = mem._buffer   # raw bytearray for fast access

        def _read_vert(v_idx: int):
            base = src_off + v_idx * stride
            x, y, z = _struct.unpack_from('<fff', flat, base)
            if diffuse_off is not None:
                dif, = _struct.unpack_from('<I', flat, base + diffuse_off)
            else:
                dif = 0xFFFFFFFF
            if uv_off is not None:
                u, v = _struct.unpack_from('<ff', flat, base + uv_off)
            else:
                u, v = 0.0, 0.0
            r, g, b, a = _d3dcolor_to_rgba(dif)
            return x, y, z, r, g, b, a, u, v

        if prim_type == D3DPT_LINELIST:
            # Expand each 2-vertex line segment into a 1px logical-space quad
            # (2 triangles = 6 verts) so it renders through the existing
            # TRIANGLE_LIST pipeline without topology switches.
            n_verts = prim_count * 6
            out_verts = bytearray(n_verts * 40)
            out_cursor = 0

            for p in range(prim_count):
                x0, y0, z0, r0, g0, b0, a0, u0, v0 = _read_vert(vert_indices[p * 2])
                x1, y1, z1, r1, g1, b1, a1, u1, v1 = _read_vert(vert_indices[p * 2 + 1])

                dx = x1 - x0
                dy = y1 - y0
                length = math.hypot(dx, dy)
                if length > 1e-6:
                    nx = (-dy / length) * 0.5
                    ny = ( dx / length) * 0.5
                else:
                    nx, ny = 0.5, 0.0

                quad = (
                    (x0 - nx, y0 - ny, z0, r0, g0, b0, a0, u0, v0),
                    (x0 + nx, y0 + ny, z0, r0, g0, b0, a0, u0, v0),
                    (x1 + nx, y1 + ny, z1, r1, g1, b1, a1, u1, v1),
                    (x0 - nx, y0 - ny, z0, r0, g0, b0, a0, u0, v0),
                    (x1 + nx, y1 + ny, z1, r1, g1, b1, a1, u1, v1),
                    (x1 - nx, y1 - ny, z1, r1, g1, b1, a1, u1, v1),
                )
                for qx, qy, qz, qr, qg, qb, qa, qu, qv in quad:
                    xn = (qx / vp_w) * 2.0 - 1.0
                    yn = (qy / vp_h) * 2.0 - 1.0
                    _struct.pack_into('<ffffffffff', out_verts, out_cursor,
                                      xn, yn, qz, 1.0, qr, qg, qb, qa, qu, qv)
                    out_cursor += 40
        else:
            n_verts = len(vert_indices)
            out_verts = bytearray(n_verts * 40)
            for i in range(n_verts):
                x, y, z, r, g, b, a, u, v = _read_vert(vert_indices[i])
                xn = (x / vp_w) * 2.0 - 1.0
                # Vulkan NDC's Y axis points DOWN by default (opposite of OpenGL),
                # same direction as D3D8 screen-space Y -- no flip needed here,
                # just rescale to [-1,1]. A GL-style "1 - y/h*2" flip (which
                # tew used before) renders everything upside down: a quad meant
                # for the top of the screen lands at the bottom instead.
                # Confirmed live via direct GPU pixel + vertex-buffer readback --
                # correct vertex data, correct color, correct UV, rendering at
                # the wrong screen location entirely.
                yn = (y / vp_h) * 2.0 - 1.0
                _struct.pack_into('<ffffffffff', out_verts, i * 40,
                                  xn, yn, z, 1.0, r, g, b, a, u, v)

        size = len(out_verts)

        # Each draw gets its own region of the shared vertex buffer instead
        # of all overwriting offset 0 -- see _state._vk_vertex_cursor's
        # docstring: vkCmdBindVertexBuffers/vkCmdDraw read buffer contents at
        # GPU execution time (Present), not at record time, so every draw
        # accumulated into one frame's command buffer needs its data to
        # still be there, undisturbed by later draws in the same frame.
        offset = _state._vk_vertex_cursor
        if offset + size > _state._vk_vertex_buffer_size:
            logger.error("d3d8",
                f"DrawPrimitive: vertex buffer exhausted (offset={offset} + "
                f"size={size} > {_state._vk_vertex_buffer_size}) — halting")
            cpu.halted = True
            cpu.fatal_halt = True
            return
        _state._vk_vertex_cursor = offset + size

        _state._vk_vertex_mapped_ptr[offset:offset + size] = bytes(out_verts)

        cmd = _state._vk_cmd_buf
        vk.vkCmdBindPipeline(cmd, vk.VK_PIPELINE_BIND_POINT_GRAPHICS,
                             _current_pipeline())
        vp = vk.VkViewport(x=0, y=0,
                           width=_state._vk_swapchain_width,
                           height=_state._vk_swapchain_height,
                           minDepth=0.0, maxDepth=1.0)
        _sx, _sy, _sw, _sh = _viewport_rect_px()
        sc = vk.VkRect2D(vk.VkOffset2D(_sx, _sy), vk.VkExtent2D(_sw, _sh))
        vk.vkCmdSetViewport(cmd, 0, 1, [vp])
        vk.vkCmdSetScissor(cmd, 0, 1, [sc])
        vk.vkCmdBindVertexBuffers(cmd, 0, 1, [_state._vk_vertex_buffer], [offset])

        # Resolve stage-0's descriptor set now, at record time, not by
        # mutating a shared set -- see idirect3d8surface.py's UnlockRect
        # (which owns creating/updating each texture's own descriptor set)
        # and _pipeline.py's docstring on why a single shared set can't work
        # here (its contents aren't read until the command buffer actually
        # executes, well after this whole frame has finished recording).
        desc_set = _state._vk_descriptor_set  # default: opaque white
        tex = _state._bound_textures.get(0, 0)
        if tex and uv_off is not None:
            surf = _get_surface_ptr(tex, 0, mem)
            entry = _alloc_registry.get(surf) if surf else None
            if entry is not None and entry.get("vk_desc_set") is not None:
                desc_set = entry["vk_desc_set"]
        vk.vkCmdBindDescriptorSets(cmd, vk.VK_PIPELINE_BIND_POINT_GRAPHICS,
                                   _state._vk_pipeline_layout, 0, 1,
                                   [desc_set], 0, None)
        vk.vkCmdDraw(cmd, n_verts, 1, 0, 0)
        logger.debug("d3d8",
            f"DrawPrimitive: prim_type={prim_type} prim_count={prim_count} "
            f"image_idx={_state._vk_current_image_idx}")
        cpu.regs[EAX] = S_OK

    dev[70] = _com_stub(stubs, "d3d8dev", "Dev::DrawPrimitive",
                _draw_primitive, 12, memory, D3DDEV_OBJ)
    dev[71] = _halt("Dev::DrawIndexedPrimitive",   20)
    dev[72] = _halt("Dev::DrawPrimitiveUP",        16)
    dev[73] = _halt("Dev::DrawIndexedPrimitiveUP", 32)
    dev[74] = _ok  ("Dev::ProcessVertices", 20)
    dev[75] = _com_stub(stubs, "d3d8dev", "Dev::CreateVertexShader",
                _create_vertex_shader, 16, memory, D3DDEV_OBJ)
    def _set_vertex_shader(cpu: CPU, mem: Memory) -> None:
        handle = mem.read32((cpu.regs[ESP] + 8) & 0xFFFFFFFF)
        _state._draw_vertex_fvf = handle
        cpu.regs[EAX] = S_OK
    dev[76] = _com_stub(stubs, "d3d8dev", "Dev::SetVertexShader",
                _set_vertex_shader, 4, memory, D3DDEV_OBJ)
    dev[77] = _com_stub(stubs, "d3d8dev", "Dev::GetVertexShader",
                _get_vertex_shader, 4, memory, D3DDEV_OBJ)
    dev[78] = _ok  ("Dev::DeleteVertexShader",         4)
    dev[79] = _ok  ("Dev::SetVertexShaderConstant",   12)
    dev[80] = _ok  ("Dev::GetVertexShaderConstant",   12)
    dev[81] = _ok  ("Dev::GetVertexShaderDeclaration", 12)
    dev[82] = _ok  ("Dev::GetVertexShaderFunction",    12)
    def _set_stream_source(cpu: CPU, mem: Memory) -> None:
        # StreamNumber=ESP+8, pStreamData=ESP+12, Stride=ESP+16
        p_buf  = mem.read32((cpu.regs[ESP] + 12) & 0xFFFFFFFF)
        stride = mem.read32((cpu.regs[ESP] + 16) & 0xFFFFFFFF)
        if p_buf:
            data_ptr = mem.read32((p_buf + 4) & 0xFFFFFFFF)  # [vtable][data_ptr][size]
            _state._draw_stream_ptr    = data_ptr
            _state._draw_stream_stride = stride
        cpu.regs[EAX] = S_OK
    dev[83] = _com_stub(stubs, "d3d8dev", "Dev::SetStreamSource",
                _set_stream_source, 12, memory, D3DDEV_OBJ)
    dev[84] = _com_stub(stubs, "d3d8dev", "Dev::GetStreamSource",
                _get_stream_source, 12, memory, D3DDEV_OBJ)
    dev[85] = _ok  ("Dev::SetIndices", 8)
    dev[86] = _ok  ("Dev::GetIndices", 8)
    dev[87] = _com_stub(stubs, "d3d8dev", "Dev::CreatePixelShader",
                _create_pixel_shader, 8, memory, D3DDEV_OBJ)
    dev[88] = _ok  ("Dev::SetPixelShader", 4)
    dev[89] = _com_stub(stubs, "d3d8dev", "Dev::GetPixelShader",
                _get_pixel_shader, 4, memory, D3DDEV_OBJ)
    dev[90] = _ok  ("Dev::DeletePixelShader",          4)
    dev[91] = _ok  ("Dev::SetPixelShaderConstant",    12)
    dev[92] = _ok  ("Dev::GetPixelShaderConstant",    12)
    dev[93] = _ok  ("Dev::GetPixelShaderFunction",    12)
    dev[94] = _ok  ("Dev::DrawRectPatch",             12)
    dev[95] = _ok  ("Dev::DrawTriPatch",              12)
    dev[96] = _ok  ("Dev::DeletePatch",                4)

    return dev
